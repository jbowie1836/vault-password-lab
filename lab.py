"""Local, throwaway Vault demonstration; not a production bootstrap tool."""
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
from urllib.error import HTTPError
from urllib.request import Request, build_opener, ProxyHandler

import app

BASE = 'http://127.0.0.1:8200/v1/'
KEY = 'secret/data/vault-password-lab/app'
POLICY = 'vault-password-lab-reader'
ACL = 'sys/policies/acl/' + POLICY
SERVICES = 'orders billing catalog ledger returns search metrics shipping products archive sessions events'.split()
CLIENT = build_opener(ProxyHandler({}), app.NoRedirects())
HERE = Path(__file__).resolve().parent


def api(token, path, payload=None, expected=(200, 204)):
    body = None if payload is None else json.dumps(payload).encode()
    req = Request(BASE + path, body, {'X-Vault-Token': token, 'Content-Type': 'application/json'})
    try:
        with CLIENT.open(req, timeout=5) as resp:
            status, data = resp.status, json.loads(resp.read() or b'{}')
    except HTTPError as err:
        status, data = err.code, {}
    if status not in expected:
        raise RuntimeError(f'{path}: unexpected HTTP {status}')
    return status, data


def rotate(admin, version):
    fresh = {name: secrets.token_urlsafe(24) for name in SERVICES}
    _, response = api(admin, KEY, {'options': {'cas': version}, 'data': fresh})
    return response['data']['version'], fresh


def demo():
    if not __debug__:
        raise RuntimeError('Run without -O so that all checks are active.')
    admin = os.environ.pop('LAB_BOOTSTRAP_TOKEN', '')
    if not admin:
        sys.exit('LAB_BOOTSTRAP_TOKEN must be supplied by the local dev operator.')
    health = api('', 'sys/seal-status')[1]
    if health['storage_type'] != 'inmem' or health['sealed']:
        sys.exit('Requires an unsealed in-memory dev Vault on loopback.')
    text = (HERE / 'reader.hcl').read_text(encoding='utf-8')
    status, policy = api(admin, ACL, expected=(200, 404))
    if status == 404:
        api(admin, ACL, {'policy': text})
    assert api(admin, ACL)[1]['data']['policy'].strip() == text.strip(), 'Different policy exists'
    code, old = api(admin, KEY, expected=(200, 404))
    if code == 404:
        start, first = rotate(admin, 0)
    else:
        start, first = old['data']['metadata']['version'], old['data']['data']
        assert set(first) == set(SERVICES), 'Different inventory exists'
    _, response = api(admin, 'auth/token/create', {
        'policies': [POLICY], 'ttl': '5m', 'explicit_max_ttl': '5m',
        'renewable': False, 'no_default_policy': True, 'display_name': 'offline-inventory'
    })
    auth = response['auth']
    token = auth['client_token']
    try:
        assert auth['policies'] == [POLICY]
        os.environ['VAULT_TOKEN'] = token
        assert app.inventory() == first
        write, _ = api(token, KEY, {'options': {'cas': 0}, 'data': {}}, (403,))
        sibling, _ = api(token, 'secret/data/vault-password-lab/outside', expected=(403,))
        end, second = rotate(admin, start)
        assert app.inventory() == second
        assert len(set(first.values()) | set(second.values())) == 2 * len(SERVICES)
        for command in (['app.py'], ['-m', 'unittest', '-v']):
            proc = subprocess.run([sys.executable, '-B', *command], cwd=HERE, capture_output=True, timeout=8)
            assert proc.returncode == 0, 'Client or integration tests failed'
            assert all(v.encode() not in proc.stdout + proc.stderr for v in [token, *second.values()])
    finally:
        os.environ.pop('VAULT_TOKEN', None)
        api(admin, 'auth/token/revoke', {'token': token})
    revoked, _ = api(token, KEY, expected=(403,))
    assert api(admin, KEY)[1]['data']['data'] == second
    print(json.dumps(dict(passwords=len(second), from_version=start, to_version=end,
        rotated=sum(first[k] != second[k] for k in second), reader_scope=auth['policies'],
        reader_ttl_seconds=auth['lease_duration'], write_status=write, sibling_status=sibling,
        revoked_status=revoked, app_reads_verified=True, tests_passed=True, vault=health['version'])))


if __name__ == '__main__':
    demo()
