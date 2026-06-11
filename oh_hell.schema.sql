-- MySQL dump 9.11
--
-- Host: localhost    Database: oh_hell
-- ------------------------------------------------------
-- Server version	4.0.24

--
-- Table structure for table `bid`
--

CREATE TABLE bid (
  bid_id INTEGER PRIMARY KEY,
  bid INTEGER NOT NULL default '0',
  deal_id INTEGER NOT NULL default '0',
  player_id INTEGER NOT NULL default '0'
);

--
-- Dumping data for table `bid`
--


--
-- Table structure for table `deal`
--

CREATE TABLE deal (
  deal_id INTEGER PRIMARY KEY,
  game_id INTEGER NOT NULL default '0',
  deal INTEGER NOT NULL default '0',
  num_cards INTEGER NOT NULL default '0',
  dealer_id INTEGER NOT NULL default '0',
  trump INTEGER default NULL
);

--
-- Dumping data for table `deal`
--


--
-- Table structure for table `game`
--

CREATE TABLE game (
  game_id INTEGER PRIMARY KEY,
  time datetime default NULL,
  winner_id INTEGER default NULL
);

--
-- Dumping data for table `game`
--


--
-- Table structure for table `game_players`
--

CREATE TABLE game_players (
  game_id INTEGER  NOT NULL default '0',
  player_id INTEGER NOT NULL default '0',
  game_order INTEGER NOT NULL default '0'
);

--
-- Dumping data for table `game_players`
--


--
-- Table structure for table `player`
--

CREATE TABLE player (
  player_id INTEGER PRIMARY KEY,
  last_name TEXT NOT NULL default '',
  first_name TEXT NOT NULL default ''
);

--
-- Dumping data for table `player`
--


--
-- Table structure for table `trick`
--

CREATE TABLE trick (
  trick_id INTEGER PRIMARY KEY,
  trick_num INTEGER NOT NULL default '0',
  winner_id INTEGER NOT NULL default '0',
  deal_id INTEGER NOT NULL default '0'
);

--
-- Dumping data for table `trick`
--


--
-- Table structure for table `trick_cards`
--

CREATE TABLE trick_cards (
  trick_id INTEGER NOT NULL default '0',
  player_id INTEGER NOT NULL default '0',
  card_num INTEGER NOT NULL default '0',
  card INTEGER NOT NULL default '0'
);

--
-- Dumping data for table `trick_cards`
--


