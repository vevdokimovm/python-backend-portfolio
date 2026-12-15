CREATE DATABASE temp;
USE temp;
CREATE TABLE person (
	PersonId INTEGER,
    PersonName VARCHAR(50),
    BirthDate DATE,
    BirthPlace VARCHAR(50),
    Address VARCHAR(50)
);

describe person;

ALTER TABLE person ADD COLUMN phone INTEGER;

ALTER TABLE person MODIFY COLUMN phone VARCHAR(11);

DESCRIBE person;

INSERT INTO person (PersonId, PersonName, BirthDate, BirthPlace, Address)
VALUES (1, 'Андрей Иванов', '1995-01-25', 'Санкт-Петербург', 'Невский пр., д.11');
INSERT INTO person
VALUES (2, 'Василий Семенов', '1995-02-20', 'Санкт-Петербург', 'Большой пр., д.17');

ALTER TABLE person DROP COLUMN phone;