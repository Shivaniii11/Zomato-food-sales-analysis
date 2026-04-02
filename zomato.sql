CREATE DATABASE zomato_project;
USE zomato_project;

-- USERS (BUYERS)
CREATE TABLE users(
user_id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100),
email VARCHAR(100),
city VARCHAR(50),
signup_date DATE
);

-- RESTAURANTS (SELLERS)
CREATE TABLE restaurants(
restaurant_id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100),
city VARCHAR(50),
area VARCHAR(50),
cuisine VARCHAR(100),
rating FLOAT
);

-- FOOD ITEMS
CREATE TABLE food_items(
food_id INT AUTO_INCREMENT PRIMARY KEY,
food_name VARCHAR(100),
category VARCHAR(50),
veg_nonveg VARCHAR(20)
);

-- MENU
CREATE TABLE menu(
menu_id INT AUTO_INCREMENT PRIMARY KEY,
restaurant_id INT,
food_id INT,
price INT,
FOREIGN KEY (restaurant_id) REFERENCES restaurants(restaurant_id),
FOREIGN KEY (food_id) REFERENCES food_items(food_id)
);

-- ORDERS
CREATE TABLE orders(
order_id INT AUTO_INCREMENT PRIMARY KEY,
user_id INT,
restaurant_id INT,
order_date DATE,
total_amount INT,
FOREIGN KEY (user_id) REFERENCES users(user_id),
FOREIGN KEY (restaurant_id) REFERENCES restaurants(restaurant_id)
);

-- ORDER DETAILS
CREATE TABLE order_details(
detail_id INT AUTO_INCREMENT PRIMARY KEY,
order_id INT,
food_id INT,
quantity INT,
price INT,
FOREIGN KEY (order_id) REFERENCES orders(order_id),
FOREIGN KEY (food_id) REFERENCES food_items(food_id)
);

-- REVIEWS
CREATE TABLE reviews(
review_id INT AUTO_INCREMENT PRIMARY KEY,
user_id INT,
restaurant_id INT,
rating FLOAT,
review TEXT,
review_date DATE
);

SELECT * FROM users;
SELECT * FROM orders;

SELECT COUNT(*) FROM orders;


