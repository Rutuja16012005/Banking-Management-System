-- Dataset: bank_db
-- Table: accounts

create table accounts(
   account_no serial primary key,
   name varchar(100) NOT null,
   phone varchar(15) NOT NULL,
   address varchar(200),
   balance numeric(10,2) DEFAULT 0
);

select * from accounts;