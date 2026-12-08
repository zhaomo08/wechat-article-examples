.mode list
CREATE TABLE orders(id INTEGER, amount_cents INTEGER, status TEXT);
INSERT INTO orders VALUES (1,10000,'paid'),(2,3000,'refunded'),(3,2000,'paid');
.testcase paid-revenue
SELECT sum(amount_cents) FROM orders WHERE status='paid';
.check 12000
.testcase paid-count
SELECT count(*) FROM orders WHERE status='paid';
.check 2
