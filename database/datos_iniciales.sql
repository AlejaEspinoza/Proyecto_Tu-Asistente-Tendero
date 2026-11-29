-- MySQL dump 10.13  Distrib 8.0.45, for Win64 (x86_64)
--
-- Host: localhost    Database: tu_asistente_tendero
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Dumping data for table `categorias`
--

LOCK TABLES `categorias` WRITE;
/*!40000 ALTER TABLE `categorias` DISABLE KEYS */;
INSERT INTO `categorias` VALUES (1,'Abarrotes','Productos básicos de la tienda'),(2,'Lácteos','Leche y productos derivados'),(3,'Bebidas','Gaseosas, jugos y agua'),(4,'Snacks y dulces','Galletas, pasabocas y golosinas'),(5,'Aseo del hogar','Productos de limpieza para el hogar'),(6,'Aseo personal','Productos para el cuidado personal');
/*!40000 ALTER TABLE `categorias` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `productos`
--

LOCK TABLES `productos` WRITE;
/*!40000 ALTER TABLE `productos` DISABLE KEYS */;
INSERT INTO `productos` VALUES (1,'Arroz Diana 500g',1,2500.00,23,'2026-11-29 01:40:31'),(2,'Azúcar blanca 1 kg',1,4500.00,15,'2026-11-29 02:14:00'),(3,'Aceite vegetal 900 ml',1,9500.00,8,'2026-11-29 02:14:00'),(4,'Pasta Doria 250 g',1,2800.00,18,'2026-11-29 02:14:00'),(5,'Lentejas 500 g',1,4200.00,12,'2026-11-29 02:14:00'),(6,'Fríjol rojo 500 g',1,6500.00,4,'2026-11-29 02:14:00'),(7,'Sal Refisal 1 kg',1,2500.00,25,'2026-11-29 02:14:00'),(8,'Harina de maíz 1 kg',1,4800.00,14,'2026-11-29 02:14:00'),(9,'Café molido 250 g',1,12500.00,7,'2026-11-29 02:14:00'),(10,'Atún en lata 160 g',1,7200.00,3,'2026-11-29 02:14:00'),(11,'Leche entera 1 litro',2,4200.00,20,'2026-11-29 02:14:00'),(12,'Leche deslactosada 1 litro',2,5200.00,10,'2026-11-29 02:14:00'),(13,'Yogur de fresa 1 litro',2,7800.00,8,'2026-11-29 02:14:00'),(14,'Queso campesino 250 g',2,8500.00,5,'2026-11-29 02:14:00'),(15,'Mantequilla 250 g',2,7200.00,12,'2026-11-29 02:14:00'),(16,'Kumis 1 litro',2,6500.00,4,'2026-11-29 02:14:00'),(17,'Coca-Cola 1.5 litros',3,6500.00,18,'2026-11-29 02:14:00'),(18,'Postobón Manzana 1.5 litros',3,5800.00,12,'2026-11-29 02:14:00'),(19,'Agua Cristal 600 ml',3,2500.00,30,'2026-11-29 02:14:00'),(20,'Jugo Hit Mango 500 ml',3,3500.00,15,'2026-11-29 02:14:00'),(21,'Gatorade 500 ml',3,4800.00,6,'2026-11-29 02:14:00'),(22,'Té helado 500 ml',3,3800.00,3,'2026-11-29 02:14:00'),(23,'Papas Margarita 110 g',4,5500.00,20,'2026-11-29 02:14:00'),(24,'Doritos 120 g',4,6200.00,14,'2026-11-29 02:14:00'),(25,'Galletas Festival',4,2800.00,21,'2026-11-29 02:14:00'),(26,'Chocolatina Jet',4,2200.00,30,'2026-11-29 02:14:00'),(27,'Galletas Oreo',4,3500.00,9,'2026-11-29 02:14:00'),(28,'Chocorramo',4,3200.00,4,'2026-11-29 02:14:00'),(29,'Detergente en polvo 1 kg',5,8500.00,12,'2026-11-29 02:14:00'),(30,'Jabón Rey en barra',5,3200.00,18,'2026-11-29 02:14:00'),(31,'Cloro 1 litro',5,4500.00,10,'2026-11-29 02:14:00'),(32,'Suavizante 1 litro',5,7800.00,6,'2026-11-29 02:14:00'),(33,'Lavaloza líquido 500 ml',5,5200.00,3,'2026-11-29 02:14:00'),(34,'Esponja para platos',5,2500.00,15,'2026-11-29 02:14:00'),(35,'Crema dental Colgate 75 ml',6,6500.00,12,'2026-11-29 02:14:00'),(36,'Cepillo dental',6,4500.00,10,'2026-11-29 02:14:00'),(37,'Champú 400 ml',6,14500.00,8,'2026-11-29 02:14:00'),(38,'Jabón de baño',6,3500.00,16,'2026-11-29 02:14:00'),(39,'Papel higiénico 4 rollos',6,9800.00,5,'2026-11-29 02:14:00'),(40,'Desodorante 150 ml',6,12500.00,4,'2026-11-29 02:14:00');
/*!40000 ALTER TABLE `productos` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `proveedores`
--

LOCK TABLES `proveedores` WRITE;
/*!40000 ALTER TABLE `proveedores` DISABLE KEYS */;
INSERT INTO `proveedores` VALUES (1,'Distribuidora La Economía','3001234567','economia@gmail.com','Bogotá','2026-11-29 02:35:05'),(2,'Lácteos El Campo','3012345678','lacteoselcampo@gmail.com','San Cristóbal, Bogotá','2026-11-29 02:35:20'),(3,'Bebidas y Refrescos del Sur','3023456789','bebidasdelsur@gmail.com','Bogotá','2026-11-29 02:35:37'),(4,'Distribuciones La Canasta','3034567890','lacanasta@gmail.com','Bogotá','2026-11-29 02:35:54'),(5,'Aseo y Hogar Colombia','3045678901','aseoyhogar@gmail.com','Bogotá','2026-11-29 02:36:10'),(6,'Comercializadora El Ahorro','3056789012','elahorro@gmail.com','Cajica','2026-11-29 02:36:28'),(7,'Distribuidora Dulce Sabor','3067890123','dulcesabor@gmail.com','Bogotá','2026-11-29 02:36:46');
/*!40000 ALTER TABLE `proveedores` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-11-29  0:42:30
