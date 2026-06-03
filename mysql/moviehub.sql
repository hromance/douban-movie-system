CREATE DATABASE moviehub
DEFAULT CHARSET utf8mb4;

USE moviehub;

CREATE TABLE users(
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE,
    password VARCHAR(255),
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE movies(
    id INT PRIMARY KEY AUTO_INCREMENT,
    movie_id VARCHAR(30),
    title VARCHAR(200),
    rate FLOAT,
    director VARCHAR(200),
    actors TEXT,
    cover VARCHAR(500),
    year VARCHAR(20),
    type VARCHAR(50),
    region VARCHAR(50),
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP
);