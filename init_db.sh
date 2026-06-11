#!/usr/bin/env bash

set -o nounset

db_file=oh_hell.db

rm -f $db_file

sqlite3 $db_file <oh_hell.schema.sql

insert_cmd="insert into player (first_name, last_name) values ('Paul', 'Carter'), ('Anne', 'Gleason'), ('Lester', 'McCann'), ('Sean', 'Carter');"

echo ${insert_cmd} | sqlite3 $db_file
