-- Run once in Databricks. If your default catalog is not called "workspace",
-- replace that name below.
CREATE SCHEMA IF NOT EXISTS workspace.order_to_cash
  COMMENT 'Order-to-cash lakehouse';

-- A volume holds files; tables come later, in the bronze layer.
CREATE VOLUME IF NOT EXISTS workspace.order_to_cash.landing
  COMMENT 'Raw files exactly as received';

SHOW VOLUMES IN workspace.order_to_cash;
