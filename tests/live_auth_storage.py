#!/usr/bin/env python3
"""Live 3ILM API acceptance tests. Use only dedicated, confirmed QA accounts.
No admin key, no passwords/tokens in output, no curriculum changes.
Run locally: python3 tests/live_auth_storage.py
"""
import base64
import getpass
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
import uuid

BASE = 'https://wdfpzajxfoqtoryptrbe.supabase.co'
SITE = 'https://al3ilm-web.vercel.app/'
KEY = 'sb_publishable_Y0-e8pj4vGVc0JlAz3Xvng_wbXFTQpy'
BUCKET = 'student-documents'
PNG = base64.b64decode(
    'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+a9/8AAAAASUVORK5CYII='
)

class CheckFailed(Exception):
    pass

def request(path, method='GET', payload=None, session=None, content_type='application/json'):
    headers = {'apikey': KEY, 'Accept': '*/*', 'Content-Type': content_type}
    if session:
        headers['Authorization'] = 'Bearer ' + session['access_token']
    if payload is not None and not isinstance(payload, bytes):
        payload = json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=payload, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=20) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as error:
        return error.code, error.read()

def check(name, valid, status):
    print(f'{name}: {"PASS" if valid else "FAIL"} (HTTP {status})', flush=True)
    if not valid:
        raise CheckFailed(name)

def credentials(label):
    email = os.environ.get(f'QA_{label}_EMAIL') or input(f'QA {label} email: ').strip()
    password = os.environ.get(f'QA_{label}_PASSWORD') or getpass.getpass(f'QA {label} password: ')
    if not email or not password:
        raise CheckFailed('Missing test credentials')
    return email, password

def login(label, email, password):
    status, body = request('/auth/v1/token?grant_type=password', 'POST',
                           {'email': email, 'password': password})
    data = json.loads(body)
    check(f'{label} confirmed login', status == 200 and bool(data.get('access_token'))
          and bool(data.get('refresh_token')) and bool(data.get('user', {}).get('email_confirmed_at')), status)
    return data

def main():
    a = b = None
    key = None
    uploaded = False
    failed = False
    try:
        with urllib.request.urlopen(SITE, timeout=20) as response:
            check('Public website', response.status == 200 and b'3ILM' in response.read(), response.status)
        ae, ap = credentials('A')
        be, bp = credentials('B')
        if ae.casefold() == be.casefold():
            raise CheckFailed('Two distinct QA accounts required')
        a = login('A', ae, ap)
        b = login('B', be, bp)
        status, body = request('/auth/v1/user', session=a)
        uid = json.loads(body).get('id')
        check('Authenticated identity', status == 200 and uid == a['user']['id']
              and uid != b['user']['id'], status)
        key = f'{uid}/qa-{uuid.uuid4().hex}.png'
        path = f'/storage/v1/object/{BUCKET}/{key}'
        private = f'/storage/v1/object/authenticated/{BUCKET}/{key}'
        status, _ = request(path, 'POST', PNG, a, 'image/png')
        uploaded = status in (200, 201)
        check('Private upload', uploaded, status)
        status, body = request(f'/storage/v1/object/list/{BUCKET}', 'POST',
                               {'prefix': uid, 'limit': 1000, 'offset': 0}, a)
        check('Owner list', status == 200 and any(
            item.get('name') == key.split('/')[1] for item in json.loads(body)), status)
        status, body = request(private, session=a)
        check('Download SHA-256 equality', status == 200 and
              hashlib.sha256(body).digest() == hashlib.sha256(PNG).digest(), status)
        status, _ = request(private, session=b)
        check('Other account denied', status in (400, 401, 403, 404), status)
        status, _ = request(private)
        check('Guest denied', status in (400, 401, 403, 404), status)
        status, body = request('/auth/v1/token?grant_type=refresh_token', 'POST',
                               {'refresh_token': a['refresh_token']})
        refreshed = json.loads(body)
        check('Session refresh', status == 200 and bool(refreshed.get('access_token'))
              and bool(refreshed.get('refresh_token')), status)
        a = refreshed
        status, _ = request('/auth/v1/user', session=a)
        check('Refreshed session valid', status == 200, status)
    except (CheckFailed, ValueError, OSError, KeyError) as error:
        # Avoid printing request bodies, account data, or exception URLs.
        print('Acceptance run incomplete:', type(error).__name__, flush=True)
        failed = True
    finally:
        if uploaded and a and key:
            try:
                status, _ = request(f'/storage/v1/object/{BUCKET}', 'DELETE',
                                    {'prefixes': [key]}, a)
                check('Test file cleanup', status in (200, 204), status)
                status, _ = request(f'/storage/v1/object/authenticated/{BUCKET}/{key}', session=a)
                check('Deleted object unavailable', status in (400, 404), status)
            except Exception:
                print('Cleanup FAIL: remove only the qa- test object from the QA account.', flush=True)
                failed = True
        for label, session in (('A', a), ('B', b)):
            if session:
                try:
                    status, _ = request('/auth/v1/logout', 'POST', {}, session)
                    check(f'{label} logout', status in (200, 204), status)
                except Exception:
                    print(f'{label} logout: FAIL', flush=True)
                    failed = True
    print('RESULT: ' + ('FAIL / INCOMPLETE' if failed else 'PASS'), flush=True)
    return 1 if failed else 0

if __name__ == '__main__':
    if len(sys.argv) > 1:
        print('Usage: python3 tests/live_auth_storage.py (interactive or QA_A/QA_B environment variables)')
        sys.exit(0 if sys.argv[1] in ('-h', '--help') else 2)
    sys.exit(main())
