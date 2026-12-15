"""Compile the project's Python 2 sources into .pyc-cache."""

import glob
import os
import py_compile
import sys
import tempfile


def main():
    if sys.version_info[:2] != (2, 7):
        sys.exit("This task requires Python 2.7.")

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cache_dir = os.path.join(root, ".pyc-cache")
    if not os.path.isdir(cache_dir):
        os.mkdir(cache_dir)

    sources = sorted(glob.glob(os.path.join(root, "*.py")))
    failures = 0
    for source in sources:
        destination = os.path.join(cache_dir, os.path.basename(source) + "c")
        fd, temp_path = tempfile.mkstemp(dir=cache_dir)
        os.close(fd)
        try:
            py_compile.compile(source, temp_path, doraise=True)
            os.rename(temp_path, destination)
        except py_compile.PyCompileError as error:
            failure = error.exc_value
            line = getattr(failure, "lineno", None) or 1
            column = getattr(failure, "offset", None) or 1
            message = getattr(failure, "msg", str(failure))
            sys.stderr.write("{}:{}:{}: {}\n".format(source, line, column, message))
            failures += 1
        finally:
            if os.path.exists(temp_path):
                os.unlink(temp_path)

    print("Python 2.7: {}/{} files compiled into .pyc-cache".format(
        len(sources) - failures, len(sources)
    ))
    return int(failures > 0)


if __name__ == "__main__":
    sys.exit(main())
