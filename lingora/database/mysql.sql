CREATE TABLE IF NOT EXISTS lingora_images (word_id INTEGER PRIMARY KEY, slug VARCHAR(64) NOT NULL, path VARCHAR(255) NOT NULL);
INSERT INTO lingora_images (word_id,slug,path) VALUES
(19,'apple','/lingora/images/apple.png'),
(50,'orange','/lingora/images/orange.png'),
(16,'bread','/lingora/images/bread.png'),
(17,'cheese','/lingora/images/cheese.png'),
(13,'coffee','/lingora/images/coffee.png'),
(15,'milk','/lingora/images/milk.png'),
(18,'egg','/lingora/images/egg.png'),
(56,'cup','/lingora/images/cup.png'),
(52,'cake','/lingora/images/cake.png'),
(53,'ice-cream','/lingora/images/ice-cream.png'),
(111,'book','/lingora/images/book.png'),
(79,'traffic-light','/lingora/images/traffic-light.png'),
(20,'house','/lingora/images/house.png'),
(23,'table','/lingora/images/table.png'),
(24,'chair','/lingora/images/chair.png'),
(25,'bed','/lingora/images/bed.png') ON DUPLICATE KEY UPDATE path=VALUES(path),slug=VALUES(slug);
