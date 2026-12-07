"""Trusted fixture bootstrap. No browser/agents; deny outbound I/O and child launch."""
import sys,os,json,runpy,unittest,io,contextlib,tempfile
from pathlib import Path
package=Path(sys.argv[1]).resolve();mode=sys.argv[2];scratch=package.parent.resolve()
for key in ['TEMP','TMP','TMPDIR']:os.environ[key]=str(scratch)
tempfile.tempdir=str(scratch)
os.chdir(package);sys.dont_write_bytecode=True
# Base standard library plus exact already-installed SDK directory only.
sys.path.insert(0,str(package))
if len(sys.argv)>3:
    sys.path.insert(1,sys.argv[3])
    # Exact existing pywin32.pth path entries; do not execute .pth import hooks.
    sdk=Path(sys.argv[3])
    for relative in ['win32','win32/lib','pythonwin']:
        sys.path.insert(2,str(sdk/relative))
roots=[package,scratch,Path(sys.base_prefix).resolve()]
if len(sys.argv)>3:roots.append(Path(sys.argv[3]).resolve())
blocked=[]
# asyncio's local wakeup socketpair is not MCP transport or an application request.
import socket

original_ipv6_capability=socket.has_ipv6
if mode!='baseline':
    # Conservative task-local capability declaration, not a platform discovery result.
    socket.has_ipv6=False
print('CAPABILITY_POLICY='+json.dumps({'configured':mode!='baseline','original_socket_has_ipv6':original_ipv6_capability,'effective_socket_has_ipv6':socket.has_ipv6,'scope':'isolated offline child only'}),flush=True)

original_pair=socket.socketpair
pair_active=False
local_pair_events=[]
def local_pair(*args,**kwargs):
    global pair_active
    pair_active=True
    try:return original_pair(*args,**kwargs)
    finally:pair_active=False
socket.socketpair=local_pair
def inside(p,roots):return any(p==r or r in p.parents for r in roots)
def audit(event,args):
    if event.startswith(('socket.','subprocess.')) or event in ['os.system','os.startfile','ctypes.dlopen']:
        # SDK optional native wheels need ctypes only for a genuine local library load.
        if event=='ctypes.dlopen':return
        if event=='socket.__new__':return
        if pair_active and event in ['socket.bind','socket.connect'] and isinstance(args[1],tuple) and args[1][0] in ['127.0.0.1','::1']:
            local_pair_events.append(event);return
        blocked.append(event);raise PermissionError('offline fixture refuses '+event)
    if event=='open' and isinstance(args[0],(str,bytes,os.PathLike)):
        p=Path(os.fsdecode(args[0])).resolve();flags=args[2]
        writing=isinstance(flags,int) and flags & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND)
        if not inside(p,[scratch] if writing else roots):
            blocked.append('open-outside-owned-roots');raise PermissionError('fixture filesystem scope denied')
    if event in ['os.remove','os.rmdir','os.mkdir','os.rename','os.replace']:
        for arg in args[:2] if event in ['os.rename','os.replace'] else args[:1]:
            if isinstance(arg,(str,bytes,os.PathLike)) and not inside(Path(os.fsdecode(arg)).resolve(),[scratch]):raise PermissionError('fixture mutation outside scratch')
sys.addaudithook(audit)
Path('receipts').mkdir(exist_ok=True)
if mode in ('baseline','controls'):
    assert 'urllib3' not in sys.modules
    import urllib3.util.connection as connection
    initial=list(blocked)
    if mode=='baseline':
        assert original_ipv6_capability is True
        assert initial==['socket.bind'],initial
        assert connection.HAS_IPV6 is False
        print('CONTROL_SUMMARY='+json.dumps({'mode':mode,'expected_denied_probe':initial,'urllib3_HAS_IPV6':connection.HAS_IPV6,'pass':True}),flush=True)
        raise SystemExit(0)
    assert socket.has_ipv6 is False and connection.HAS_IPV6 is False
    assert initial==[],initial
    controls=[]
    def denied(label,expected,fn):
        before=len(blocked)
        try:fn()
        except PermissionError as error:
            assert str(error)=='offline fixture refuses '+expected,str(error)
        else:raise AssertionError('effect was not denied: '+label)
        assert blocked[before:]==[expected],blocked[before:]
        controls.append({'name':label,'event':expected,'denied_before_effect':True})
    for family,host in [(socket.AF_INET,'127.0.0.1'),(socket.AF_INET,'192.0.2.1'),(socket.AF_INET6,'::1'),(socket.AF_INET6,'2001:db8::1')]:
        for operation in ('bind','connect'):
            with socket.socket(family,socket.SOCK_STREAM) as sock:
                denied(str(family)+' '+host+' '+operation,'socket.'+operation,lambda:getattr(sock,operation)((host,9 if operation=='connect' else 0)))
    denied('DNS','socket.getaddrinfo',lambda:socket.getaddrinfo('p066.invalid',443))
    import subprocess
    denied('child launch','subprocess.Popen',lambda:subprocess.Popen([sys.executable,'-c','raise SystemExit(99)']))
    denied('shell launch','os.system',lambda:os.system('echo FORBIDDEN'))
    count=len(blocked)
    import asyncio
    loop=asyncio.new_event_loop();loop.close()
    assert len(blocked)==count
    assert local_pair_events and set(local_pair_events)<=set(['socket.bind','socket.connect'])
    print('CONTROL_SUMMARY='+json.dumps({'mode':mode,'configured_import_forbidden_attempts':initial,'controls':controls,'all_denied_events':blocked,'stdlib_wakeup_events':local_pair_events,'pass':True}),flush=True)
    raise SystemExit(0)
elif mode=='test':
    module=next(package.glob('test_*.py')).stem
    suite=unittest.defaultTestLoader.loadTestsFromName(module)
    def ids(s):
        for item in s:
            if isinstance(item,unittest.TestSuite):yield from ids(item)
            else:yield item.id()
    names=list(ids(suite));print('TEST_IDS='+json.dumps(names),flush=True)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    print('TEST_SUMMARY='+json.dumps({'test_ids':names,'run':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skips':len(result.skipped),'forbidden_attempts':blocked}),flush=True)
    raise SystemExit(0 if result.wasSuccessful() and result.testsRun==len(names) else 1)
elif mode=='example':runpy.run_path(str(package/'example.py'),run_name='__main__')
else:raise ValueError('unknown mode')
print('BOUNDARY='+json.dumps({'forbidden_attempts':blocked,'network_or_subprocess_calls_allowed':0}))
