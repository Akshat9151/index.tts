import sys

# Temporary stub module to bypass the missing descript-audiotools
# This allows the code to continue working while we debug the package issue

class StubModule:
    def __getattr__(self, name):
        return self

sys.modules['descript_audiotools'] = StubModule()
sys.modules['descript_audiotools.ml'] = StubModule()