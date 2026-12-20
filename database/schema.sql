CREATE TABLE IF NOT EXISTS monthly_kpis (
    month_start DATE NOT NULL,
    region VARCHAR(32) NOT NULL,
    product_category VARCHAR(32) NOT NULL,
    sales_channel VARCHAR(32) NOT NULL,
    revenue DECIMAL(14,2) NOT NULL,
    operating_cost DECIMAL(14,2) NOT NULL,
    total_orders INT NOT NULL,
    customer_count INT NOT NULL,
    units_sold INT NOT NULL,
    profit DECIMAL(14,2) NOT NULL,
    PRIMARY KEY (
        month_start,
        region,
        product_category,
        sales_channel
    )
);
