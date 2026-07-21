import secrets
import string
import argparse
parser=argparse.ArgumentParser()
parser.add_argument("--length",type=int,default=8)
parser.add_argument("--no-symbols",action='store_true')
args=parser.parse_args()
if args.no_symbols:
    alphabet=string.ascii_letters + string.digits
else:
    alphabet=string.ascii_letters + string.digits+string.punctuation
password="".join(secrets.choice(alphabet) for i in range(args.length))
print(password)