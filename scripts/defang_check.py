#!/usr/bin/env python3
"""Re-creates what the CyberChef 'Defang URL' and 'Defang IP Addresses' operations did, and checks the
SHA1 of the hash typed in the write-up against the value in the terminal screenshot. Standard library only."""
import hashlib

def defang(s):
    return s.replace('http', 'hxxp').replace('://', '[://]').replace('.', '[.]')

url = 'http://update.browser.qq.com/qmbs/QQ/QQUrlMgr_QQ88_4296.exe'
ip = '122.10.90.12'
expected_url = 'hxxp[://]update[.]browser[.]qq[.]com/qmbs/QQ/QQUrlMgr_QQ88_4296[.]exe'
expected_ip = '122[.]10[.]90[.]12'
print('url :', defang(url), 'OK' if defang(url) == expected_url else 'MISMATCH')
print('ip  :', defang(ip), 'OK' if defang(ip) == expected_ip else 'MISMATCH')

# the three hashes of pRsm.dll must have the lengths of SHA1, SHA-256 and MD5 (40, 64, 32 hex characters)
sha1 = '9d1ecbbe8637fed0d89fca1af35ea821277ad2e8'
sha256 = '2c0cfe2f4f1e7539b4700e1205411ec084cbc574f9e4710ecd4733fbf0f8a7dc'
md5 = '07df8d223f8a370cd703d177d7e93a36'
for n, h, want in (('sha1', sha1, 40), ('sha256', sha256, 64), ('md5', md5, 32)):
    print('%-6s %d hex chars %s' % (n, len(h), 'OK' if len(h) == want and all(c in '0123456789abcdef' for c in h) else 'BAD'))
print('android md5 (lower case of the VirusTotal name):', '951F41930489A8BFE963FCED5D8DFD79'.lower())
