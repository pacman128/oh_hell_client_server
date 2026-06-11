#!/usr/bin/env python3

import argparse
import GameState
import ohhellquery
import database


def main(args: argparse.Namespace) -> None:

  db = database.open_database(args.database)

  for f in args.xml_files:
    parser = GameState.GameXMLParser()
    gameState = parser.parse(f)

    print('Registering:', f)
    ohhellquery.add_game_to_db(db, gameState)

if __name__ == '__main__':

  parser = argparse.ArgumentParser(description='Register Oh Hell game in db')

  parser.add_argument('-d',
                      '--database',
                      default='oh_hell.db',
                      help='Path to SQLLite database file (default: oh_hell.db)')
  parser.add_argument('xml_files', nargs='+')

  main(parser.parse_args())
