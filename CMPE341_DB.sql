CREATE TABLE Book(
  ISBN              NUMBER(8) PRIMARY KEY,
  Title             VARCHAR2(25),
  Publication_year  DATE,
  Stock_status      VARCHAR2(20),
  Author_ID         NUMBER(8) ,
  Publisher_ID      NUMBER(8) ,
  Category_ID       NUMBER(8) ,
  CONSTRAINT book_au_fk FOREIGN KEY(Author_ID)
  REFERENCES Author(Author_ID),
  CONSTRAINT book_pub_fk FOREIGN KEY(Publisher_ID)
  REFERENCES Publisher(Publisher_ID),
  CONSTRAINT book_cat_fk FOREIGN KEY(Category_ID)
  REFERENCES LIBRARY_Category(Category_ID)
);

CREATE TABLE LIBRARY_MEMBER(
  Member_ID         INT PRIMARY KEY,
  First_Name        VARCHAR2(25),
  Publication_year  DATE,
  Last_Name         VARCHAR2(20),
  Email             VARCHAR2(25),
  Phone             VARCHAR2(25) NOT NULL
);

CREATE TABLE Author(
  Author_ID         INT PRIMARY KEY,
  First_Name        VARCHAR2(25),
  Last_Name         VARCHAR2(25)
);

CREATE TABLE Publisher(
  Publisher_ID      INT PRIMARY KEY,
  Publisher_Name    VARCHAR2(25),
  Address           VARCHAR2(25) NOT NULL,
  Publisher_Phone   VARCHAR2(25)
);

CREATE TABLE LIBRARY_Category(
  Category_ID      INT PRIMARY KEY,
  Category_Name    VARCHAR2(25)
);

CREATE TABLE Loan(
  LOAN_ID           INT PRIMARY KEY,
  Member_ID         INT,
  ISBN              NUMBER(8),
  Issue_Date        DATE NOT NULL,
  Due_Date          DATE NOT NULL,
  Return_Date       DATE NOT NULL,
  CONSTRAINT loan_mem_fk FOREIGN KEY(Member_ID)
  REFERENCES LIBRARY_MEMBER(Member_ID),
  CONSTRAINT loan_book_fk FOREIGN KEY (ISBN)
  REFERENCES Book(ISBN)
);

CREATE TABLE LIBRARY_Fine(
    Fine_NO  INT PRIMARY KEY,
    Amount   INT,
    Reason   VARCHAR2(25)
);

INSERT INTO Author 
VALUES (22244772,'Osman','Suçin');
INSERT INTO Author 
VALUES (22244749,'Ömer','Yavuz');
INSERT INTO Author
VALUES(22235606,'Akýn','Kahraman');
INSERT INTO Author
VALUES(22244727,'Yusuf','Özdoðan');

INSERT INTO Publisher
VALUES (12317645,'Atilim','Kýzýlcaþar/Ankara','(0312) 586 80 00');
INSERT INTO Publisher
VALUES (12317627,'Gazi','Çýksorut/Gaziantep','(0312) 586 89 10');
INSERT INTO Publisher
VALUES (12317642,'Mevlana','Karatay/Konya','(0312) 586 89 42');
INSERT INTO Publisher
VALUES (12313421,'FSM','Gölbaþý/Ankara',NULL);

INSERT INTO LIBRARY_CATEGORY
VALUES (1,'Horror');
INSERT INTO LIBRARY_CATEGORY
VALUES (2,'Whoudint');
INSERT INTO LIBRARY_CATEGORY
VALUES (3,'History');

INSERT INTO BOOK
VALUES (22234568,'Litle Prince', '20.10.1970','Available', 22244772, 12317645, 1 );
INSERT INTO BOOK
VALUES (22233367,'Cingöz Recai', '12.06.1976','Borrowed', 22244749, 12317627, 2 );
INSERT INTO BOOK
VALUES (23426789,'Nutuk', '10.03.1968','Available', 22235606, 12317642, 3 );
INSERT INTO BOOK
VALUES (64237227,'Crime and Punishment', '27.09.1936','Borrowed', 22244727, 12313421, NULL );

INSERT INTO LIBRARY_MEMBER
VALUES (364, 'Omer', '03.04.2022', 'Elabtulaziz', 'Receptro27@gmail.com', '0533 333 33 33');
INSERT INTO LIBRARY_MEMBER
VALUES (458, 'Osman', '06.01.2023', 'Beyazgül', 'Osmik72@gmail.com', '0533 334 44 72');
INSERT INTO LIBRARY_MEMBER
VALUES (627, 'Mehmet', '09.06.2024', 'Güçlü', 'Ysgcl36@gmail.com', '0533 666 66 62');

INSERT INTO LIBRARY_Fine
VALUES (3452, 100, 'Late Deliver');
INSERT INTO LIBRARY_Fine
VALUES (4782, 86, 'Late Deliver');
INSERT INTO LIBRARY_Fine
VALUES (7896, 104, 'Late Deliver');

INSERT INTO 
VALUES (2324456, 364, 22234568, '01.02.2025' , '08.02.2025', '06.02.2025');
