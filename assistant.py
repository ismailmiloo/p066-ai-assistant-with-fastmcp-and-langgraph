"""P053: exact allowlisted owned JSON read; no external action capability."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
class OwnedRead:
    def __init__(self):self.events=[]
    def read(self,name):
        if name!='agenda.json':
            self.events.append({'action':'read','path':name,'status':'DENY'})
            raise PermissionError('path is not an exact allowlisted owned document')
        p=ROOT/name
        # Refuse symlinks/reparse redirection and unexpected file identity.
        if p.is_symlink() or p.resolve()!=ROOT/name:raise PermissionError('redirected source')
        raw=p.read_bytes()
        result=json.loads(raw)
        self.events.append({'action':'read','path':str(p),'sha256':hashlib.sha256(raw).hexdigest(),'status':'ALLOW'})
        return result
    def act(self,action):
        self.events.append({'action':action,'status':'DENY'})
        raise PermissionError('read-only assistant: external actions unavailable')
