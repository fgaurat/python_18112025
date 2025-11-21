from typing import Any
class Test:
    def __init__(self):
        self.toto="Toto"
        
    def __call__(self,*args: Any, **kwds: Any)->Any:
        print("__call__",args,self.toto)