SELECT * FROM product;

SELECT * FROM description;

SELECT
	prod.id,
	prod.name,
    ds.id,
    ds.descr
FROM product prod
JOIN description ds
ON (prod.id = ds.id);

SELECT *
FROM product prod
JOIN description ds
ON (prod.id = ds.id);