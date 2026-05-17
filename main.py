# Minigit INIT BABYYY
import os
import argparse

parser = argparse.ArgumentParser("minigit")
subparser = parser.add_subparsers(dest="command")

# ini
subparser.add_parser("init")
subparser.add_parser("status")

args = parser.parse_args()

if args.command == "init":
    path = ".minigit"
    if os.path.exists(path):
        print("Repository already exists in this root folder!")
    else:
        os.makedirs(path)
        os.makedirs(f"{path}/objects")
        os.makedirs(f"{path}/refs")
        os.makedirs(f"{path}/HEAD")

        print("Initialized empty minigit repository in the root folder!")

elif args.command == "status":
    print(f"Current mignit repo status: ")
