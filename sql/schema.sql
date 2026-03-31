-- Sales Performance Dashboard Schema
-- Author: Praveena Ayyappan

-- ─── Dimension Tables ─────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS dim_date (
    date_id      INT PRIMARY KEY,
    full_date    DATE       NOT NULL,
    year         SMALLINT,
    quarter      TINYINT,
    month        TINYINT,
    month_name   VARCHAR(12),
    week         TINYINT,
    day_of_week  VARCHAR(10),
    is_weekend   BOOLEAN
);

CREATE TABLE IF NOT EXISTS dim_product (
    product_id   INT PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(200) NOT NULL,
    category     VARCHAR(100),
    sub_category VARCHAR(100),
    unit_cost    DECIMAL(10,2)
);

CREATE TABLE IF NOT EXISTS dim_customer (
    customer_id   INT PRIMARY KEY AUTO_INCREMENT,
    customer_name VARCHAR(200),
    segment       ENUM('Consumer','Corporate','Home Office'),
    region        VARCHAR(100),
    city          VARCHAR(100),
    state         VARCHAR(100)
);

-- ─── Fact Table ──────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS fact_sales (
    order_id      VARCHAR(20)    PRIMARY KEY,
    date_id       INT,
    product_id    INT,
    customer_id   INT,
    quantity      INT            NOT NULL,
    unit_price    DECIMAL(10,2)  NOT NULL,
    discount      DECIMAL(5,4)   DEFAULT 0,
    revenue       DECIMAL(12,2)  GENERATED ALWAYS AS (quantity * unit_price * (1 - discount)) STORED,
    cost          DECIMAL(12,2),
    profit        DECIMAL(12,2)  GENERATED ALWAYS AS (revenue - cost) STORED,
    FOREIGN KEY (date_id)     REFERENCES dim_date(date_id),
    FOREIGN KEY (product_id)  REFERENCES dim_product(product_id),
    FOREIGN KEY (customer_id) REFERENCES dim_customer(customer_id)
);

-- ─── KPI Indexes ─────────────────────────────────────────────────────────────
CREATE INDEX idx_sales_date     ON fact_sales(date_id);
CREATE INDEX idx_sales_product  ON fact_sales(product_id);
CREATE INDEX idx_sales_customer ON fact_sales(customer_id);
