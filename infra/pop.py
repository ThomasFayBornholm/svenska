#!/usr/bin/python3
import sys
import json

src_dir = "/var/www/html/svenska/lists/"

while True:
    inp = input("root word_class options: ")
    tokens = inp.split(" ")
    if len(tokens) < 3:
        continue
    root = tokens[0]
    word_class = tokens[1]
    opts = tokens[2].split(",")
    if word_class == "n":
        src_file = "substantiv-conj"
    elif word_class == "a":
        src_file = "adjektiv-conj"
    elif word_class == "v":
        src_file = "verb-conj"
    elif word_class == "p":
        src_file = "preposition-conj"

    with open(src_dir + src_file,"r") as fh:
        opt_dict = json.load(fh)
        cur_len = len(opt_dict)
        if root not in opt_dict:
            opt_dict[root] = []
        for el in opts:
            val = el.replace("~",root)
            if val not in opt_dict[root]:
                opt_dict[root].append(val)
        if len(opt_dict) >= cur_len:
            with open(src_dir + src_file,"w") as fh:
                json.dump(opt_dict,fh,ensure_ascii=False,indent=4)
            
