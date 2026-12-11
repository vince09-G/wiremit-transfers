
INSERT INTO customers (full_name, email, phone) VALUES
('John Moyo', 'john@example.com', '0771234567'),
('Mary Ndlovu', 'mary@example.com', '0777654321'),
('Peter Dube', 'peter@example.com', '0772345678'),
('Grace Ncube', 'grace@example.com', '0779876543');

INSERT INTO recipients (customer_id, full_name, account_number, bank_name) VALUES
(1, 'Peter Moyo', '1234567890', 'CBZ'),
(1, 'Sarah Moyo', '1234567891', 'FBC'),
(2, 'Sarah Ndlovu', '0987654321', 'Stanbic'),
(3, 'James Dube', '5678901234', 'NMB');

INSERT INTO transfers
(customer_id, recipient_id, amount, fee, total, status, created_at)
VALUES
(1, 1, 100.00, 3.00, 103.00, 'PENDING', CURRENT_TIMESTAMP - INTERVAL '2 hours'),
(1, 2, 50.00, 2.00, 52.00, 'PAID', CURRENT_TIMESTAMP - INTERVAL '5 days'),
(1, 1, 200.00, 6.00, 206.00, 'FAILED', CURRENT_TIMESTAMP - INTERVAL '3 days'),
(1, 2, 75.00, 2.25, 77.25, 'CANCELLED', CURRENT_TIMESTAMP - INTERVAL '1 day'),
(2, 3, 150.00, 4.50, 154.50, 'PENDING', CURRENT_TIMESTAMP - INTERVAL '30 minutes'),
(2, 3, 300.00, 9.00, 309.00, 'PAID', CURRENT_TIMESTAMP - INTERVAL '2 days'),
(2, 3, 80.00, 2.40, 82.40, 'FAILED', CURRENT_TIMESTAMP - INTERVAL '4 days'),
(3, 4, 500.00, 15.00, 515.00, 'PENDING', CURRENT_TIMESTAMP - INTERVAL '3 hours'),
(3, 4, 250.00, 7.50, 257.50, 'PAID', CURRENT_TIMESTAMP - INTERVAL '6 days'),
(3, 4, 40.00, 2.00, 42.00, 'CANCELLED', CURRENT_TIMESTAMP - INTERVAL '12 hours');
