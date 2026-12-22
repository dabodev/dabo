import uuid
from subprocess import PIPE
from subprocess import Popen


def getRandomUUID(as_str: bool = True) -> str | uuid.UUID:
    _id = uuid.uuid4()
    return str(_id) if as_str else _id


def getMachineUUID(as_str: bool = True) -> str | uuid.UUID:
    _id = uuid.uuid1()
    return str(_id) if as_str else _id


def runproc(
    cmd: str | list[str],
    wait: bool = True,
    return_bytes: bool = False,
    split_terms: bool = False,
    shell: bool = False,
) -> Popen | tuple[str, str] | tuple[bytes, bytes]:
    """
    Runs the specified `cmd` in a separate process.

    If `wait` is False, returns the process immediately. If `wait` is True, it waits for the process
    to complete, and returns a 2-tuple containing the (std_out, std_err) output of the called
    process. By default, the returned bytes are decoded to str, but by specifying
    `return_bytes=True`, the raw bytes will be returned instead.

    `split_terms` will take a str command and split it into a list by words, passing the list of
    terms to the subprocess instead of a single string. This is needed by some programs, but most of
    the time a single string works fine.

    If for some reason you need the features of the shell, pass `shell` as True.
    """
    split_cmd: list[str] = cmd.split(" ") if split_terms else []
    kwargs: dict = dict(stdin=PIPE, stdout=PIPE, stderr=PIPE)
    # pylint: disable=consider-using-with
    proc: Popen = Popen(split_cmd or cmd, shell=shell, close_fds=True, **kwargs)
    if wait:
        stdout_bytes: bytes
        stderr_bytes: bytes
        stdout_bytes, stderr_bytes = proc.communicate()
        if return_bytes:
            return stdout_bytes, stderr_bytes
        else:
            return stdout_bytes.decode("utf-8"), stderr_bytes.decode("utf-8")
    return proc
