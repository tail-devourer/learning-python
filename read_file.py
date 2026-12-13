from sys import argv

def read_file(rfile=None):
    if not rfile:
        rfile = input("What file do you wanna read? ")

    file = open(rfile, 'r')
    contents = file.read()
    file.close()

    return contents

def write_file(contents, wfile=None):
    if not wfile:
        wfile = input("Where do you wanna write the contents? ")

    file = open(wfile, 'w')
    file.write(contents)
    file.close()

if __name__ == '__main__':
    rfile = None
    wfile = None

    if len(argv) > 1:
        rfile = argv[1]
    if len(argv) > 2:
        wfile = argv[2]

    c = read_file(rfile)
    print("Here's the file contents:", c, sep='\n')
    write_file(c, wfile)
