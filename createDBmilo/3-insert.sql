\c milofirstphase

-- Table: users
INSERT INTO users ("id", "name", email, password, subscriptionplan, created_at, updated_at) VALUES
(1, 'John Doe', 'john.doe@example.com', 'hashedpassword1', 'Basic', NOW(), NOW()),
(2, 'Jane Smith', 'jane.smith@example.com', 'hashedpassword2', 'Premium', NOW(), NOW());
(3, 'Miguel Elizalde', 'miguel@example.com', 'hashedpassword3', 'Basic', NOW(), NOW());
ALTER SEQUENCE users_id_seq RESTART WITH 4;

-- Table: shop_accounts
INSERT INTO shop_accounts ("id", user_id, shopname, apiKey, apiSecret, apiToken, created_at, updated_at) VALUES
(1, 1, 'Johns Shop', 'apiKey123', 'apiSecret123', 'apiToken123', NOW(), NOW()),
(2, 2, 'Janes Boutique', 'apiKey456', 'apiSecret456', 'apiToken456', NOW(), NOW());
(3, 3, 'Janes Ship', 'apiKey457', 'apiSecret457', 'apiToken457', NOW(), NOW());
ALTER SEQUENCE shop_accounts_id_seq RESTART WITH 4;

-- Table: products
INSERT INTO products ("id", userid, "name", category, cost, price, inventorycount, created_at, updated_at) VALUES
(1, 1, 'Product A', 'Category 1', 10.0, 15.0, 100, NOW(), NOW()),
(2, 2, 'Product B', 'Category 2', 20.0, 30.0, 50, NOW(), NOW());
(3, 3, 'Product C', 'Category 3', 30.0, 45.0, 75, NOW(), NOW());
ALTER SEQUENCE products_id_seq RESTART WITH 4;

-- Table: sales
INSERT INTO sales ("id", productid, userid, date, quantity, totalamount, created_at, updated_at) VALUES
(1, 1, 1, NOW(), 2, 30.0, NOW(), NOW()),
(2, 2, 2, NOW(), 1, 30.0, NOW(), NOW());
(3, 3, 3, NOW(), 3, 135.0, NOW(), NOW());
ALTER SEQUENCE sales_id_seq RESTART WITH 4;

-- Table: advertisements
INSERT INTO advertisements ("id", userid, campaignname, startdate, enddate, clicks, conversions, created_at, updated_at) VALUES
(1, 1, 'Campaign A', NOW(), NOW() + INTERVAL '7 days', 100, 5.0, NOW(), NOW()),
(2, 2, 'Campaign B', NOW(), NOW() + INTERVAL '10 days', 200, 10.0, NOW(), NOW());
(3, 3, 'Campaign C', NOW(), NOW() + INTERVAL '5 days', 50, 2.5, NOW(), NOW());
ALTER SEQUENCE advertisements_id_seq RESTART WITH 4;

-- Table: mlmodels
INSERT INTO mlmodels ("id", modelname, description, apiKey, apiSecret, apiToken, version, created_at, updated_at) VALUES
(1, 'Model A', 'Description for Model A', 'apiKey123', 'apiSecret123', 'apiToken123', 'v1.0', NOW(), NOW()),
(2, 'Model B', 'Description for Model B', 'apiKey456', 'apiSecret456', 'apiToken456', 'v2.0', NOW(), NOW());
(3, 'Model C', 'Description for Model C', 'apiKey457', 'apiSecret457', 'apiToken457', 'v3.0', NOW(), NOW());
ALTER SEQUENCE mlmodels_id_seq RESTART WITH 4;
-- Table: recommendations
INSERT INTO recommendations ("id", shop_account_id, mlmodel_id, type, message, status, priority, created_at, updated_at) VALUES
(1, 1, 1, 'Type A', 'Recommendation message A', 'Pending', 'High', NOW(), NOW()),
(2, 2, 2, 'Type B', 'Recommendation message B', 'Completed', 'Medium', NOW(), NOW());
(3, 3, 3, 'Type C', 'Recommendation message C', 'Pending', 'Low', NOW(), NOW());
ALTER SEQUENCE recommendations_id_seq RESTART WITH 4;
