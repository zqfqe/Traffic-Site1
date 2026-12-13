"""Shared bounded public HTTPS transport. No crawling, redirects, proxies, cookies or ledger writes."""
import http.client
import ipaddress
import socket
import ssl
import time
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser

UA='WebsiteBacklinkEvidence/1.0'
MAX_BYTES=1024*1024
TIMEOUT=8
class Stop(Exception):pass

def url_parts(url,allowed):
    p=urlsplit(url)
    try: port=p.port
    except ValueError: raise Stop('invalid_port')
    h=p.hostname
    if p.scheme!='https' or not h or p.username is not None or p.password is not None or port not in (None,443):
        raise Stop('https_443_only')
    if h not in allowed or not h.isascii() or '.' not in h or h.endswith('.'):
        raise Stop('host_not_explicitly_allowed')
    try: ipaddress.ip_address(h)
    except ValueError: pass
    else: raise Stop('ip_literal')
    return p

def public_ips(host,resolver=socket.getaddrinfo):
    infos=resolver(host,443,type=socket.SOCK_STREAM)
    ips=sorted({i[4][0] for i in infos})
    if not ips or any(not ipaddress.ip_address(i).is_global or ipaddress.ip_address(i).is_multicast for i in ips):
        raise Stop('non_public_dns')
    return ips

class PinnedHTTPS(http.client.HTTPSConnection):
    def __init__(self,host,ip,timeout=TIMEOUT):
        super().__init__(host,443,timeout=timeout,context=ssl.create_default_context())
        self.ip=ip
    def connect(self):
        raw=socket.create_connection((self.ip,443),timeout=self.timeout)
        try:self.sock=self._context.wrap_socket(raw,server_hostname=self.host)
        except Exception:
            raw.close();raise

def fetch(url,allowed,deadline=None):
    p=url_parts(url,allowed)
    if deadline is not None and time.monotonic()>=deadline:raise Stop('budget_exhausted')
    ip=public_ips(p.hostname)[0]
    timeout=min(TIMEOUT,max(0.1,deadline-time.monotonic())) if deadline is not None else TIMEOUT
    c=PinnedHTTPS(p.hostname,ip,timeout)
    try:
        path=p.path or '/'
        if p.query:path+='?'+p.query
        c.request('GET',path,headers={'User-Agent':UA,'Accept':'text/html,text/plain','Accept-Encoding':'identity','Connection':'close'})
        r=c.getresponse()
        if 300<=r.status<400:raise Stop('redirect_requires_review')
        encoding=r.getheader('Content-Encoding','identity').lower()
        if encoding!='identity':raise Stop('encoded_response')
        length=r.getheader('Content-Length')
        if length and (not length.isdigit() or int(length)>MAX_BYTES):raise Stop('size_limit')
        body=bytearray()
        while True:
            if deadline is not None and time.monotonic()>=deadline:raise Stop('budget_exhausted')
            if c.sock is not None:
                c.sock.settimeout(min(TIMEOUT,max(0.1,deadline-time.monotonic())) if deadline is not None else TIMEOUT)
            part=r.read1(min(16384,MAX_BYTES+1-len(body)))
            body.extend(part)
            if len(body)>MAX_BYTES:raise Stop('size_limit')
            if not part:break
        return r.status,r.headers,bytes(body)
    finally:c.close()

def text_body(headers,body):
    charset=headers.get_content_charset() or 'utf-8'
    try:return body.decode(charset,errors='replace')
    except LookupError:return body.decode('utf-8',errors='replace')

def robot_delay(url,allowed,request,deadline):
    p=url_parts(url,allowed);robot='https://'+p.hostname+'/robots.txt'
    status,headers,body=request(robot,allowed,deadline)
    if status in (404,410):return 2
    if status!=200:raise Stop('robots_unavailable')
    if headers.get_content_type() not in ('text/plain','application/octet-stream'):raise Stop('robots_invalid_content')
    rp=RobotFileParser();rp.parse(text_body(headers,body).splitlines())
    if not rp.can_fetch(UA,url):raise Stop('robots_disallowed')
    delay=rp.crawl_delay(UA) or 0
    rate=rp.request_rate(UA)
    if rate and rate.requests>0:delay=max(delay,rate.seconds/rate.requests)
    if delay>30:raise Stop('robots_delay_exceeds_budget')
    return max(2,delay)

