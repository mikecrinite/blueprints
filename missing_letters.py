import sys
import logging
import argparse
from collections import defaultdict
from pathlib import Path
import json

def load_file(filename):
    return Path(filename).read_text(encoding="utf-8")

def prep_content(content):
    return content.split("\n")

def parse_day(lines):
    # make a grid of ranks and files
    rooms = defaultdict(list)

    # remove OUTER_ROOMs until we determine that it can have paintings
    if lines[0].startswith('OUTER ROOM'):
        out_room = lines.pop(0)

    # the list should be in order from A to E, 1 to 9
    # make a grid [letter]1-9 
    for line in lines:
        clean_line = line.rstrip("\r\n")

        if not clean_line:
            continue

        # check if room is actually empty
        parts = clean_line.split("-")
        if len(parts) == 2:
            # it's just a rank/file and then empty space as per the template
            continue
        
        if len(parts) > 1:
            empty = True
            for i in range(1, len(parts)):
                if not parts[i].isspace():
                    empty = False
            if empty:
                continue

        room = parse_room(clean_line)
        rooms[room['rank']].append(room)
    return rooms
        

def parse_room(line):
    parts = line.replace(" ", "").split("-")

    rank = parts[0][0:1]
    file = parts[0][1:2]

    paintings = parts[1]

    missing_letter = "_"
    if paintings is not None and paintings != "":
        words = paintings.split("/")
        index_of_open = words[1].find("(")
        missing_letter = words[1][index_of_open + 1: index_of_open + 2] 

    return {"rank": rank.strip(), "file": file.strip(), "letter": missing_letter}

def create_grid(dict_vals):
    lines = []
    for i in range(1,10):
        line = ""
        for item in ['A', 'B', 'C', 'D', 'E']:
            if item != 'A':
                line += " "
            
            letter = "*"
            rooms = dict_vals[item]

            for room in rooms:
                if room['file'] == str(i):
                    letter = room['letter']

            line += letter
        lines.append(line)
    lines.reverse()
    for line in lines:
        print(line)
    return lines

def test_parse_room():
    result = parse_room("E1 - TAG/(S)TAG       - BLACK PAWN   - PARLOR (COIN PURSE!)")
    assert result is not None
    assert result['rank'] == "E" 
    assert result['file'] == "1"
    assert result['letter'] == "S"

def test_parse_day():
    content = load_file("test.text")
    lines = prep_content(content)
    result = parse_day(lines)
    assert result is not None
    assert len(result['A']) == 1
    assert len(result['B']) == 7
    assert len(result['C']) == 6
    assert len(result['D']) == 5
    assert len(result['E']) == 4

def test_create_grid():
    # TODO: It looks like when we changed formats to include chess pieces, it 
    #       broke the *-> undrawn rooms _-> actually empty rooms piece, so
    #       I guess we gotta go dig through and fix that somehow
    pass

if __name__ == "__main__":
    test_parse_room()
    test_parse_day()
    content = prep_content(load_file('day18.text'))
    day = parse_day(content)
    #print(json.dumps(day, indent=4))
    result = create_grid(day)
    #print(result)

