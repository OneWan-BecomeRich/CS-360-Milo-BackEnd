\c milofirstphase

-- Table: users
CREATE TABLE users (
    "id" SERIAL PRIMARY KEY,
    "name" VARCHAR NOT NULL,
    email VARCHAR UNIQUE NOT NULL,
    "password" VARCHAR NOT NULL,
    subscriptionplan VARCHAR,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Table: shop_accounts
CREATE TABLE shop_accounts (
    "id" SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL, 
    shopname VARCHAR NOT NULL,
    apikey VARCHAR,
    apisecret VARCHAR,
    apitoken VARCHAR,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
	FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Table: products
CREATE TABLE products (
    "id" SERIAL PRIMARY KEY,
    userid INTEGER NOT NULL, 
    "name" VARCHAR NOT NULL,
    category VARCHAR,
    "cost" FLOAT NOT NULL,
    price FLOAT NOT NULL,
    inventorycount INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
	FOREIGN KEY (userid) REFERENCES users("id")
);

-- Table: sales
CREATE TABLE sales (
    "id" SERIAL PRIMARY KEY,
    productid INTEGER NOT NULL, 
    userid INTEGER NOT NULL, 
    "date" TIMESTAMP,
    quantity INTEGER NOT NULL,
    totalamount FLOAT NOT NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
	FOREIGN KEY (productid) REFERENCES products("id"),
	FOREIGN KEY (userid) REFERENCES users("id")
);

-- Table: advertisements
CREATE TABLE advertisements (
    "id" SERIAL PRIMARY KEY,
    userid INTEGER NOT NULL, 
    campaignname VARCHAR NOT NULL,
    startdate TIMESTAMP,
    enddate TIMESTAMP,
    clicks INTEGER DEFAULT 0,
    conversions FLOAT DEFAULT 0.0,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
	FOREIGN KEY (userid) REFERENCES users("id")
);

-- Table: mlmodels
CREATE TABLE mlmodels (
    "id" SERIAL PRIMARY KEY,
    modelname VARCHAR NOT NULL,
    "description" TEXT,
    apikey VARCHAR,
    apisecret VARCHAR,
    apitoken VARCHAR,
    "version" VARCHAR NOT NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Table: recommendations
CREATE TABLE recommendations (
    "id" SERIAL PRIMARY KEY,
    shop_account_id INTEGER NOT NULL, 
    mlmodel_id INTEGER NOT NULL, 
    "type" VARCHAR NOT NULL,
    "message" TEXT,
    "status" VARCHAR DEFAULT 'Pending',
    "priority" VARCHAR DEFAULT 'Medium',
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
	FOREIGN KEY (shop_account_id) REFERENCES shop_accounts("id"),
	FOREIGN KEY (mlmodel_id) REFERENCES mlmodels("id")
);

