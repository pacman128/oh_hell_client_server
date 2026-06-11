#!/usr/bin/env python3

from GameState import *
from card import *

def replay_game( gameState ):
  playersList = gameState.getPlayers()

  players = ['']*len(playersList)
  for player in playersList:
    players[int(player[0])] = player[1]
    
  scores = [0]*len(players)
  for hand in gameState.getHands():
    scores = replay_hand( players, hand, scores)
    report_scores( players, scores)

def replay_hand( players, hand, scores ):
  print('')
  print('*** Deal of %d cards by %s ***' % (hand.getNumCards(),
                                            players[hand.getDealer()]))
  trump = hand.getTrump()
  if trump >= 0:
    print('Trump is %s' % cardToString(trump))
  else:
    print('No trump')
    
  print_deals(hand, players)
  print_bids(hand, players)
  print('')
  i = 1
  for trick in hand.getTricks():
    print('*** Trick #%d ***' % i)
    print_trick(trick, players, trump)
    i = i + 1
  delta_scores = print_hand_results(hand, players)
  new_scores = [0]*len(scores)
  for i in range(len(scores)):
    new_scores[i] = scores[i] + delta_scores[i]
  return new_scores

def print_deals( hand, players):
  hands = hand.getHands()
  for i in range(len(players)):
    print('%s\'s cards:' % players[i]) 
    for c in hands[i]:
      print('\t' + cardToString(c))

def print_bids( hand, players):
  bids = hand.getBids()
  numPlayers = len(players)
  id = (hand.getDealer() + 1) % numPlayers
  for i in range(numPlayers):
    print(players[id], 'bid', bids[id])
    id = (id + 1) % numPlayers

def print_trick(trick, players, trump):
  cards = trick.getCards()
  for id, c in cards:
    print('%s played %s' % (players[id],cardToString(c)))

def print_hand_results( hand, players):
  print('')
  print('*** Results of hand ***')
  delta_scores = [0]*len(players)
  tricksMade = hand.getTricksMade()
  bids = hand.getBids()
  for i in range(len(players)):
    print('%s made %d tricks,' % (players[i], tricksMade[i]), end=' ') 
    if tricksMade[i] == bids[i]:
      delta_scores[i] = 10 + bids[i]*bids[i]
      print('made %d points' % delta_scores[i])
    elif tricksMade[i] < bids[i]:
      delta_scores[i] = 5*(tricksMade[i] - bids[i])
      print('went down %d points' %  -delta_scores[i])
    else:
      print('went over')
  return delta_scores

def report_scores(players, scores):
  print('')
  print('*** Player scores ***')
  for i in range(len(players)):
    print('%s has %d points' % (players[i], scores[i]))



if __name__ == '__main__':
  import sys
  parser = GameXMLParser()
  gameState = parser.parse(sys.argv[1])
  replay_game(gameState)
