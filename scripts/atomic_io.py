import json
import os
from contextlib import contextmanager
from pathlib import Path
import tempfile


@contextmanager
def atomic_writer(path,mode):
    path=Path(path)
    fd,temporary=tempfile.mkstemp(dir=path.parent,prefix="."+path.name+".",suffix=".tmp")
    try:
        with os.fdopen(fd,mode) as stream:
            yield stream
        os.replace(temporary,path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def json_write(path,obj):
    with atomic_writer(path,"w") as stream:
        json.dump(obj,stream,indent=2,allow_nan=False)
        stream.write("\n")
