CREATE DATABASE IF NOT EXISTS game;
USE game;
CREATE TABLE players (
    id INT PRIMARY KEY,
    points INT NOT NULL DEFAULT 0,
    last_claim DATE
);
INSERT INTO players (id) VALUES (1), (2);
