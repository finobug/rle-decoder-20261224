import os


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(in_dir)[0]
    fd = os.open(in_dir + '/' + name, os.O_RDONLY)
    data = os.read(fd, 1048576)
    while len(data) == 1048576:
        data += os.read(fd, 1048576)

    # Single letters by code point, and repeats of each letter up to 16.
    t = (b'',) * 97 + (b'a', b'b', b'c', b'd', b'e', b'f', b'g', b'h', b'i',
                        b'j', b'k', b'l', b'm', b'n', b'o', b'p', b'q', b'r',
                        b's', b't', b'u', b'v', b'w', b'x', b'y', b'z')
    r = [tuple(t[l] * c for c in range(17)) if 97 <= l <= 122 else ()
         for l in range(124)]

    # Turn digit characters into their values 0-9 and the final LF into
    # '{' (123), a sentinel past 'z' that flushes the last run.
    data = data.translate(bytes.maketrans(b'0123456789\n',
                                           bytes(range(10)) + b'{'))
    out = bytearray()
    append = out.append
    extend = out.extend
    c = 0
    n = 0
    for b in data:
        if b < 97:
            n = n * 10 + b
        else:
            if n == 1:
                append(c)
            elif n <= 16:
                if n:
                    extend(r[c][n])
            else:
                extend(t[c] * n)
            c = b
            n = 0
    if c < 123 and n:
        if n == 1:
            append(c)
        elif n <= 16:
            extend(r[c][n])
        else:
            extend(t[c] * n)
    append(10)

    fd = os.open(out_dir + '/' + name[:-2] + 'out',
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o666)
    written = os.write(fd, out)
    while written < len(out):
        written += os.write(fd, out[written:])


main()
