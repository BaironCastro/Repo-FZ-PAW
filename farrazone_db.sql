-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 27-08-2025 a las 02:37:56
-- Versión del servidor: 8.4.3
-- Versión de PHP: 8.3.16

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `farrazone_db`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `accounts_reservador`
--

CREATE TABLE `accounts_reservador` (
  `id` bigint NOT NULL,
  `fecha_nacimiento` date NOT NULL,
  `genero` varchar(1) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `tipo_documento` varchar(15) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `documento` varchar(50) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `usuario_id` bigint NOT NULL,
  `saldo` decimal(10,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `accounts_reservador`
--

INSERT INTO `accounts_reservador` (`id`, `fecha_nacimiento`, `genero`, `tipo_documento`, `documento`, `usuario_id`, `saldo`) VALUES
(1, '2003-11-19', 'M', 'CEDULA', '34343434234', 6, 0.00),
(2, '1998-07-11', 'M', 'EXTRANJERIA', '3423423434', 7, 0.00),
(3, '2004-06-09', 'F', 'EXTRANJERIA', '21312321323', 20, 0.00),
(4, '1987-09-28', 'M', 'PASAPORTE', '12323233', 21, 0.00),
(5, '2012-06-06', 'M', 'EXTRANJERIA', '123232323', 23, 0.00),
(6, '2004-04-09', 'F', 'CEDULA', '543645', 25, 0.00),
(7, '1998-04-04', 'M', 'CEDULA', '1010999090', 27, 0.00);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `accounts_tipousuario`
--

CREATE TABLE `accounts_tipousuario` (
  `id` bigint NOT NULL,
  `tipo` varchar(50) COLLATE utf8mb4_spanish2_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `accounts_tipousuario`
--

INSERT INTO `accounts_tipousuario` (`id`, `tipo`) VALUES
(1, 'Superadmin'),
(2, 'RESERVADOR'),
(3, 'GESTOR_BAR');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `accounts_usuario`
--

CREATE TABLE `accounts_usuario` (
  `id` bigint NOT NULL,
  `password` varchar(128) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `nombre` varchar(50) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `apellido` varchar(50) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `username` varchar(50) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `email` varchar(100) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `telefono` varchar(15) COLLATE utf8mb4_spanish2_ci DEFAULT NULL,
  `fecha_registro` datetime(6) NOT NULL,
  `ultimo_login` datetime(6) NOT NULL,
  `is_admin` tinyint(1) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `is_superadmin` tinyint(1) NOT NULL,
  `tipo_usuario_id` bigint NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `accounts_usuario`
--

INSERT INTO `accounts_usuario` (`id`, `password`, `last_login`, `is_superuser`, `nombre`, `apellido`, `username`, `email`, `telefono`, `fecha_registro`, `ultimo_login`, `is_admin`, `is_staff`, `is_active`, `is_superadmin`, `tipo_usuario_id`) VALUES
(1, 'pbkdf2_sha256$600000$kcPQWu6CWmmxvgMuRvRDs0$a1qeuWNqptLBG5hEmRjZqQPQDwlObYkv7ajy0bSbE5A=', '2025-08-26 01:37:59.205454', 0, 'Bairon', 'Castro', 'AdmonBairon', 'farrazoneapp@gmail.com', NULL, '2025-06-29 21:53:09.615876', '2025-06-29 21:53:09.615899', 0, 1, 1, 1, 1),
(6, 'pbkdf2_sha256$600000$VvU4YU8AwOtLUxA4BHaElO$d7+aTHStREi3F8hkjDFEnd63SE2msp/iRWs4huaMIcY=', '2025-08-17 18:54:43.350304', 0, 'reservador6', 'reservador6', 'reservador6', 'reservador6@gmail.com', '4324343', '2025-06-29 22:31:02.319872', '2025-06-29 22:31:02.319894', 0, 0, 1, 0, 2),
(7, 'pbkdf2_sha256$600000$nQDsgQObq89hMybXab7zZU$36EVwEV/0Y2ES3OsAa9i8jD1wdRURP22eFnYaQGky94=', '2025-08-26 19:14:45.353200', 0, 'reservador7', 'reservador7', 'reservador7', 'reservador7@gmail.com', '32423432434', '2025-06-29 23:02:23.022594', '2025-06-29 23:02:23.022617', 0, 0, 1, 0, 2),
(9, 'pbkdf2_sha256$600000$SaRP0kIyM9yrF5TmnTPYnX$KLGOTPxe6uLSiCnb4NB28/tzFVbX2lJ1YCElNPY0CzA=', NULL, 0, 'GestorBar2', 'GestorBar2', 'GestorBar2', 'GestorBar2@gmail.com', NULL, '2025-06-30 01:56:07.693178', '2025-06-30 01:56:07.693196', 0, 0, 1, 0, 3),
(10, 'pbkdf2_sha256$600000$wZPqmi7Cqj8Dy9OW1CjYQ1$Eij0dEcyZeHMdAbVTqX6XHA+Bis/MMG1drSoCBboU9k=', '2025-06-30 02:00:45.318332', 0, 'GestorBar3', 'GestorBar3', 'GestorBar3', 'GestorBar3@gmail.com', NULL, '2025-06-30 02:00:45.313615', '2025-06-30 02:00:45.313636', 0, 0, 1, 0, 3),
(11, 'pbkdf2_sha256$600000$qX34TqSynf5KClzfjMAmMY$UkrQeOg241keglwgHq1e8Z0TsU5kXLs/5Z/I8WVok60=', '2025-06-30 02:34:38.316465', 0, 'GestorBar4', 'GestorBar4', 'GestorBar4', 'GestorBar4@gmail.com', NULL, '2025-06-30 02:33:27.229635', '2025-06-30 02:33:27.229654', 0, 0, 1, 0, 3),
(12, 'pbkdf2_sha256$600000$byLfbfOJPVLYBipKnT7UXJ$ymtYtcC+VqRqlXS5nH6mApEORcND2KZ96fzCSOpUy+w=', '2025-06-30 02:37:00.875002', 0, 'GestorBar5', 'GestorBar5', 'GestorBar5', 'GestorBar5@gmail.com', NULL, '2025-06-30 02:36:24.569850', '2025-06-30 02:36:24.569871', 0, 0, 1, 0, 3),
(13, 'pbkdf2_sha256$600000$MO3GEGQNo1UBxxEbqfziMT$yyxLQACX9/My83+mc6ZqKHsqnzOURHshfRtn12BxZSU=', '2025-08-25 21:20:40.935230', 0, 'GestorBar7', 'GestorBar7', 'GestorBar7', 'GestorBar7@gmail.com', NULL, '2025-06-30 02:42:36.695964', '2025-06-30 02:42:36.695988', 0, 0, 1, 0, 3),
(14, 'pbkdf2_sha256$600000$xG0IjPcv3m8faajNz5QlVK$vnlDNOGNEva1JAiOSPsJP9bx4qKM8Bh+hBUeov8Q7jY=', '2025-06-30 02:54:24.348405', 0, 'GestorBar8', 'GestorBar8', 'GestorBar8', 'GestorBar8@gmail.com', NULL, '2025-06-30 02:53:53.588000', '2025-06-30 02:53:53.588018', 0, 0, 1, 0, 3),
(15, 'pbkdf2_sha256$600000$Ennx3Kp3IgjOtsbhJnHjPg$GNc4UO/N3GH9RVmDSrSrVF9Lo10OYuWUTu0Lrh9xuhc=', '2025-06-30 02:57:15.824420', 0, 'GestorBar9', 'GestorBar9', 'GestorBar9', 'GestorBar9@gmail.com', NULL, '2025-06-30 02:57:15.820150', '2025-06-30 02:57:15.820170', 0, 0, 1, 0, 3),
(16, 'pbkdf2_sha256$600000$WEbmWRPN28uw9191cDIc4C$hGl+/LzXdSWlzGqg913kEQkMnnSLZp89jaZXGB1nO34=', '2025-06-30 03:01:36.824198', 0, 'GestorBar10', 'GestorBar10', 'GestorBar10', 'GestorBar10@gmail.com', NULL, '2025-06-30 03:00:11.527119', '2025-06-30 03:00:11.527141', 0, 0, 1, 0, 3),
(17, 'pbkdf2_sha256$600000$ENydfo6MIkqUSsKenX4AwY$Pw61bVUsFzWmDb7id18k2MXTY0Q+04a0g4xTIboceTo=', '2025-08-26 17:08:24.168354', 0, 'GestorBar11', 'GestorBar111', 'GestorBar11', 'GestorBar11@gmail.com', '3184561111', '2025-06-30 03:02:37.754098', '2025-06-30 03:02:37.754117', 0, 0, 1, 0, 3),
(18, 'pbkdf2_sha256$600000$RqWXJ6m7l1V8LkXLRVQR75$jHjhBthmFmrjsJYex29T9m9kjwJS6xNQInR4xCSxnLU=', '2025-06-30 03:49:12.083596', 0, 'GestorBar12', 'GestorBar12', 'GestorBar12', 'GestorBar12@gmail.com', '3151211212', '2025-06-30 03:48:44.060508', '2025-06-30 03:48:44.060533', 0, 0, 1, 0, 3),
(19, 'pbkdf2_sha256$600000$KLCu4mx5MXDPUEYd4V0esa$YQghzN/K0B8F4iA5REjM5HCiIUGQQyDQ3FMQrY8ZgbU=', '2025-06-30 16:12:41.523587', 0, 'GestorBar133', 'GestorBar133', 'GestorBar13', 'GestorBar13@gmail.com', '3151331313', '2025-06-30 16:12:15.595053', '2025-06-30 16:12:15.595075', 0, 0, 1, 0, 3),
(20, 'pbkdf2_sha256$600000$ue6OAHg0plPjC70sCYxyMa$5RxBoI4n4G/v/ELltXRA+unuIgSpjdlZsaB/1fysz68=', '2025-06-30 16:36:14.071938', 0, 'reservador8', 'reservador8', 'reservador8', 'reservador8@gmail.com', '34342434', '2025-06-30 16:36:14.063475', '2025-06-30 16:36:14.063498', 0, 0, 1, 0, 2),
(21, 'pbkdf2_sha256$600000$2tnMJVepPqlKjxHebgzMoC$lOSZR1o0or8T+/WxbqhI8pCC7bTVDuivjdfSyH2RW+4=', '2025-08-04 23:46:54.559861', 0, 'reservador9', 'reservador9', 'reservador9', 'reservador9@gmail.com', '123232323', '2025-06-30 16:40:29.367233', '2025-06-30 16:40:29.367251', 0, 0, 1, 0, 2),
(22, 'pbkdf2_sha256$600000$Nw6RSDwpq5sD42yE5inZDg$i5pRt2VlaIl0PaHVzG+Uj6jQ/qz4j2sqT+ncj93brXE=', '2025-06-30 16:45:00.149190', 0, 'GestorBar14', 'GestorBar14', 'GestorBar14', 'GestorBar14@gmail.com', '1232321323', '2025-06-30 16:43:12.921443', '2025-06-30 16:43:12.921461', 0, 0, 1, 0, 3),
(23, 'pbkdf2_sha256$600000$e4Pa1oEdcqU472LvhTojwS$ONqXKiMcgrIqUiA7/F7wPKGco/38BETu/a/iXS9mSqQ=', '2025-07-08 19:23:09.693994', 0, 'reservador10', 'reservador10', 'reservador10', 'reservador10@gmail.com', '212321323', '2025-07-08 19:23:09.688511', '2025-07-08 19:23:09.688530', 0, 0, 1, 0, 2),
(24, 'pbkdf2_sha256$600000$8RmzcqV0ism5xSDdXQE8zg$1s9EYfUAUwPp6WXOiOCrdNNV/1o5GmJ/183LEhgXYYI=', '2025-08-09 23:06:10.415192', 0, 'GestorBar15', 'GestorBar15', 'GestorBar15', 'GestorBar15@gmail.com', '1232132323', '2025-07-08 19:26:58.709671', '2025-07-08 19:26:58.709690', 0, 0, 1, 0, 3),
(25, 'pbkdf2_sha256$600000$cgMjQLFuK3Z8rCybmxgHxx$WjrDqN4k3i1EtXsbqbfF1G1xBhvT1HW3LaoRS/Q64w0=', '2025-08-09 23:27:39.638919', 0, 'Esteban', 'Vega', 'adasds', 'Estebanvega@gmail.com', '1232321323', '2025-08-09 23:27:39.632047', '2025-08-09 23:27:39.632112', 0, 0, 1, 0, 2),
(26, 'pbkdf2_sha256$600000$oBtZGtS2S0tcVrtcjOAHWS$S42ORdpLXuokbq1S17phjO6IgOzCswvGqv4L/0d3AyE=', '2025-08-19 01:23:36.807808', 0, 'Bar Prueba', 'MercadoPago', 'BarMercadoPago', 'BarMercadoPago@gmail.com', '3503500000', '2025-08-18 15:55:46.045085', '2025-08-18 15:55:46.045234', 0, 0, 1, 0, 3),
(27, 'pbkdf2_sha256$600000$EPjKKQfSCGuRqMlEHSVVuE$WjZ7Km2Ypsz+rcktS6ZP78jzsZKLy0YcEeAu9mU318g=', '2025-08-26 19:19:43.694582', 0, 'C.P. Reservador', 'Test', 'T.P. -Reservador', 'TestReservador@gmail.com', '3503501111', '2025-08-18 16:14:33.833218', '2025-08-18 16:14:33.833235', 0, 0, 1, 0, 2);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `accounts_usuario_groups`
--

CREATE TABLE `accounts_usuario_groups` (
  `id` bigint NOT NULL,
  `usuario_id` bigint NOT NULL,
  `group_id` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `accounts_usuario_user_permissions`
--

CREATE TABLE `accounts_usuario_user_permissions` (
  `id` bigint NOT NULL,
  `usuario_id` bigint NOT NULL,
  `permission_id` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int NOT NULL,
  `name` varchar(150) COLLATE utf8mb4_spanish2_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint NOT NULL,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int NOT NULL,
  `name` varchar(255) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) COLLATE utf8mb4_spanish2_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add content type', 4, 'add_contenttype'),
(14, 'Can change content type', 4, 'change_contenttype'),
(15, 'Can delete content type', 4, 'delete_contenttype'),
(16, 'Can view content type', 4, 'view_contenttype'),
(17, 'Can add session', 5, 'add_session'),
(18, 'Can change session', 5, 'change_session'),
(19, 'Can delete session', 5, 'delete_session'),
(20, 'Can view session', 5, 'view_session'),
(21, 'Can add usuario', 6, 'add_usuario'),
(22, 'Can change usuario', 6, 'change_usuario'),
(23, 'Can delete usuario', 6, 'delete_usuario'),
(24, 'Can view usuario', 6, 'view_usuario'),
(25, 'Can add tipo usuario', 7, 'add_tipousuario'),
(26, 'Can change tipo usuario', 7, 'change_tipousuario'),
(27, 'Can delete tipo usuario', 7, 'delete_tipousuario'),
(28, 'Can view tipo usuario', 7, 'view_tipousuario'),
(29, 'Can add Reservador', 8, 'add_reservador'),
(30, 'Can change Reservador', 8, 'change_reservador'),
(31, 'Can delete Reservador', 8, 'delete_reservador'),
(32, 'Can view Reservador', 8, 'view_reservador'),
(33, 'Can add gestor bar', 9, 'add_gestorbar'),
(34, 'Can change gestor bar', 9, 'change_gestorbar'),
(35, 'Can delete gestor bar', 9, 'delete_gestorbar'),
(36, 'Can view gestor bar', 9, 'view_gestorbar'),
(37, 'Can add localidad', 10, 'add_localidad'),
(38, 'Can change localidad', 10, 'change_localidad'),
(39, 'Can delete localidad', 10, 'delete_localidad'),
(40, 'Can view localidad', 10, 'view_localidad'),
(41, 'Can add tipo bebida', 11, 'add_tipobebida'),
(42, 'Can change tipo bebida', 11, 'change_tipobebida'),
(43, 'Can delete tipo bebida', 11, 'delete_tipobebida'),
(44, 'Can view tipo bebida', 11, 'view_tipobebida'),
(45, 'Can add Tipo de Música', 12, 'add_tipomusica'),
(46, 'Can change Tipo de Música', 12, 'change_tipomusica'),
(47, 'Can delete Tipo de Música', 12, 'delete_tipomusica'),
(48, 'Can view Tipo de Música', 12, 'view_tipomusica'),
(49, 'Can add ubicacion', 13, 'add_ubicacion'),
(50, 'Can change ubicacion', 13, 'change_ubicacion'),
(51, 'Can delete ubicacion', 13, 'delete_ubicacion'),
(52, 'Can view ubicacion', 13, 'view_ubicacion'),
(53, 'Can add bebida', 14, 'add_bebida'),
(54, 'Can change bebida', 14, 'change_bebida'),
(55, 'Can delete bebida', 14, 'delete_bebida'),
(56, 'Can view bebida', 14, 'view_bebida'),
(57, 'Can add categoria evento', 15, 'add_categoriaevento'),
(58, 'Can change categoria evento', 15, 'change_categoriaevento'),
(59, 'Can delete categoria evento', 15, 'delete_categoriaevento'),
(60, 'Can view categoria evento', 15, 'view_categoriaevento'),
(61, 'Can add evento', 16, 'add_evento'),
(62, 'Can change evento', 16, 'change_evento'),
(63, 'Can delete evento', 16, 'delete_evento'),
(64, 'Can view evento', 16, 'view_evento'),
(65, 'Can add tipo reserva', 17, 'add_tiporeserva'),
(66, 'Can change tipo reserva', 17, 'change_tiporeserva'),
(67, 'Can delete tipo reserva', 17, 'delete_tiporeserva'),
(68, 'Can view tipo reserva', 17, 'view_tiporeserva'),
(69, 'Can add reserva', 18, 'add_reserva'),
(70, 'Can change reserva', 18, 'change_reserva'),
(71, 'Can delete reserva', 18, 'delete_reserva'),
(72, 'Can view reserva', 18, 'view_reserva'),
(73, 'Can add metodo pago', 19, 'add_metodopago'),
(74, 'Can change metodo pago', 19, 'change_metodopago'),
(75, 'Can delete metodo pago', 19, 'delete_metodopago'),
(76, 'Can view metodo pago', 19, 'view_metodopago'),
(77, 'Can add pago', 20, 'add_pago'),
(78, 'Can change pago', 20, 'change_pago'),
(79, 'Can delete pago', 20, 'delete_pago'),
(80, 'Can view pago', 20, 'view_pago'),
(81, 'Can add Marca', 21, 'add_marca'),
(82, 'Can change Marca', 21, 'change_marca'),
(83, 'Can delete Marca', 21, 'delete_marca'),
(84, 'Can view Marca', 21, 'view_marca'),
(85, 'Can add Tipo de Bebida', 22, 'add_tipobebida'),
(86, 'Can change Tipo de Bebida', 22, 'change_tipobebida'),
(87, 'Can delete Tipo de Bebida', 22, 'delete_tipobebida'),
(88, 'Can view Tipo de Bebida', 22, 'view_tipobebida'),
(89, 'Can add Presentación', 23, 'add_presentacion'),
(90, 'Can change Presentación', 23, 'change_presentacion'),
(91, 'Can delete Presentación', 23, 'delete_presentacion'),
(92, 'Can view Presentación', 23, 'view_presentacion'),
(93, 'Can add Bebida del Bar', 24, 'add_bebidabar'),
(94, 'Can change Bebida del Bar', 24, 'change_bebidabar'),
(95, 'Can delete Bebida del Bar', 24, 'delete_bebidabar'),
(96, 'Can view Bebida del Bar', 24, 'view_bebidabar'),
(97, 'Can add reserva bebida', 25, 'add_reservabebida'),
(98, 'Can change reserva bebida', 25, 'change_reservabebida'),
(99, 'Can delete reserva bebida', 25, 'delete_reservabebida'),
(100, 'Can view reserva bebida', 25, 'view_reservabebida');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `bars_gestorbar`
--

CREATE TABLE `bars_gestorbar` (
  `id` bigint NOT NULL,
  `nombre_bar` varchar(100) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `pagina_web` varchar(200) COLLATE utf8mb4_spanish2_ci DEFAULT NULL,
  `imagen_bar` varchar(100) COLLATE utf8mb4_spanish2_ci DEFAULT NULL,
  `valor_cover` decimal(10,2) NOT NULL,
  `descripcion` longtext COLLATE utf8mb4_spanish2_ci NOT NULL,
  `codigo_vestimenta` varchar(20) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `horario_bar` varchar(40) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `NIT` varchar(15) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `saldo` int NOT NULL,
  `tipo_musica_id` bigint NOT NULL,
  `usuario_id` bigint NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `bars_gestorbar`
--

INSERT INTO `bars_gestorbar` (`id`, `nombre_bar`, `pagina_web`, `imagen_bar`, `valor_cover`, `descripcion`, `codigo_vestimenta`, `horario_bar`, `NIT`, `saldo`, `tipo_musica_id`, `usuario_id`) VALUES
(1, 'bar4', NULL, 'bar_images/bar4.jpg', 10000.00, 'dsgfgfg', 'SMART_CASUAL', '8pm', '123456789012346', 0, 13, 11),
(3, 'barbar', NULL, 'bar_images/barbar.jpg', 12000.00, 'fadfdfd', 'CASUAL', '8pm', '123456789009876', 0, 13, 12),
(5, 'bar7', NULL, 'bar_images/bar7.jpg', 12000.00, 'dasdsd', 'NO_APLICA', '8pm', '123456789012312', 0, 12, 13),
(9, 'bar8', NULL, 'bar_images/bar8.jpg', 12000.00, 'asdsds', 'SMART_CASUAL', '8pm', '123456789012345', 0, 11, 14),
(10, 'bar10', NULL, 'bar_images/bar10.jpg', 11000.00, 'asdsdsd', 'CASUAL', '8pm', '1234567890', 0, 9, 16),
(11, 'bar111', NULL, 'bar_images/bar111.jpg', 11000.00, 'asdsdsd', 'CASUAL', '10pm', '1234512345', 0, 8, 17),
(12, 'bar12', NULL, 'bar_images/bar12.jpg', 12345.00, 'sdasdsd', 'SMART_CASUAL', '4pm', '1234512312', 0, 13, 18),
(13, 'bar133', NULL, 'bar_images/bar133.jpg', 13000.00, 'asdsdsd', 'SMART_CASUAL', '10pm', '1234123412', 0, 14, 19),
(14, 'bar14', NULL, 'bar_images/bar14.jpg', 12000.00, 'asdsds', 'CASUAL', '10pm', '1234123411', 0, 13, 22),
(15, 'bar15', NULL, 'bar_images/bar15.jpg', 12600.00, 'asdsdsadasds', 'CASUAL', '8pm', '3453451233', 0, 5, 24),
(16, 'Mercado PagoBar', 'https://www.BarPruebaMercadoPago.com/', 'bar_images/mercado_pagobar.jpg', 1.00, 'Este bar es para realizar las pruebas de integración con MercadoPago', 'CASUAL', '8pm', '1010111199', 0, 4, 26);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `bars_localidad`
--

CREATE TABLE `bars_localidad` (
  `id` bigint NOT NULL,
  `ciudad` varchar(50) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `localidad` varchar(100) COLLATE utf8mb4_spanish2_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `bars_localidad`
--

INSERT INTO `bars_localidad` (`id`, `ciudad`, `localidad`) VALUES
(1, 'Bogotá', 'Antonio Nariño'),
(2, 'Bogotá', 'Barrios Unidos'),
(3, 'Bogotá', 'Bosa'),
(4, 'Bogotá', 'Chapinero'),
(5, 'Bogotá', 'Ciudad Bolívar'),
(6, 'Bogotá', 'Engativá'),
(7, 'Bogotá', 'Fontibón'),
(8, 'Bogotá', 'Kennedy'),
(9, 'Bogotá', 'La Candelaria'),
(10, 'Bogotá', 'Los Mártires'),
(11, 'Bogotá', 'Puente Aranda'),
(12, 'Bogotá', 'Rafael Uribe Uribe'),
(13, 'Bogotá', 'San Cristóbal'),
(14, 'Bogotá', 'Santa Fe'),
(15, 'Bogotá', 'Soacha'),
(16, 'Bogotá', 'Suba'),
(17, 'Bogotá', 'Sumapaz'),
(18, 'Bogotá', 'Teusaquillo'),
(19, 'Bogotá', 'Tunjuelito'),
(20, 'Bogotá', 'Usaquén'),
(21, 'Bogotá', 'Usme');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `bars_tipomusica`
--

CREATE TABLE `bars_tipomusica` (
  `id` bigint NOT NULL,
  `tipo` varchar(50) COLLATE utf8mb4_spanish2_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `bars_tipomusica`
--

INSERT INTO `bars_tipomusica` (`id`, `tipo`) VALUES
(1, 'Bachata'),
(2, 'Crossover'),
(3, 'Cumbia & Música Tropical'),
(4, 'Dance hall & Reggae'),
(5, 'Electrónica & House'),
(6, 'Hip-Hop & Rap & R&B'),
(7, 'Jazz & Blues'),
(8, 'Música Clásica & Instrumental'),
(9, 'Pop & Comercial'),
(10, 'Popular & Norteña Rave'),
(11, 'Reggaetón & Urbano'),
(12, 'Rock & Metal & Punk'),
(13, 'Salsa & Merengue'),
(14, 'Vallenato'),
(15, 'Otro');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `bars_ubicacion`
--

CREATE TABLE `bars_ubicacion` (
  `id` bigint NOT NULL,
  `direccion` varchar(100) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `bar_id` bigint NOT NULL,
  `localidad_id` bigint NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `bars_ubicacion`
--

INSERT INTO `bars_ubicacion` (`id`, `direccion`, `bar_id`, `localidad_id`) VALUES
(1, 'CARRERA 44 #50-60', 1, 18),
(3, 'Carrera 34 56 78', 3, 7),
(5, 'Carrera 45 89 55', 5, 16),
(7, 'Carrera 45 89 55', 9, 17),
(8, 'calle 45 67 32', 10, 12),
(9, 'calle 45 67 32', 11, 17),
(10, 'Carrera 45 89 55', 12, 13),
(11, 'Carrera 45 89 55', 13, 8),
(12, 'Carrera 45 89 55', 14, 16),
(13, 'CARRERA 44 #50-60', 15, 16),
(14, 'Carrera 100 99 00', 16, 16);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext COLLATE utf8mb4_spanish2_ci,
  `object_repr` varchar(200) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `action_flag` smallint UNSIGNED NOT NULL,
  `change_message` longtext COLLATE utf8mb4_spanish2_ci NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` bigint NOT NULL
) ;

--
-- Volcado de datos para la tabla `django_admin_log`
--

INSERT INTO `django_admin_log` (`id`, `action_time`, `object_id`, `object_repr`, `action_flag`, `change_message`, `content_type_id`, `user_id`) VALUES
(1, '2025-06-29 22:53:24.342212', '5', 'reservador5@gmail.com', 3, '', 6, 1),
(2, '2025-06-29 22:53:24.344448', '4', 'reservador4@gmail.com', 3, '', 6, 1),
(3, '2025-06-29 22:53:24.346455', '3', 'reservador2@gmail.com', 3, '', 6, 1),
(4, '2025-06-29 22:53:24.348080', '2', 'reservador1@gmail.com', 3, '', 6, 1),
(5, '2025-06-30 01:55:44.803852', '8', 'GestorBar2@gmail.com', 3, '', 6, 1),
(6, '2025-06-30 03:35:28.036907', '11', 'bar1111', 2, '[{\"changed\": {\"fields\": [\"NIT\"]}}]', 9, 1),
(7, '2025-06-30 03:38:11.741190', '11', 'bar111', 2, '[{\"changed\": {\"fields\": [\"NIT\"]}}]', 9, 1);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int NOT NULL,
  `app_label` varchar(100) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `model` varchar(100) COLLATE utf8mb4_spanish2_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(8, 'accounts', 'reservador'),
(7, 'accounts', 'tipousuario'),
(6, 'accounts', 'usuario'),
(1, 'admin', 'logentry'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(14, 'bars', 'bebida'),
(9, 'bars', 'gestorbar'),
(10, 'bars', 'localidad'),
(11, 'bars', 'tipobebida'),
(12, 'bars', 'tipomusica'),
(13, 'bars', 'ubicacion'),
(4, 'contenttypes', 'contenttype'),
(24, 'drinks', 'bebidabar'),
(21, 'drinks', 'marca'),
(23, 'drinks', 'presentacion'),
(22, 'drinks', 'tipobebida'),
(15, 'events', 'categoriaevento'),
(16, 'events', 'evento'),
(19, 'payments', 'metodopago'),
(20, 'payments', 'pago'),
(18, 'reservations', 'reserva'),
(25, 'reservations', 'reservabebida'),
(17, 'reservations', 'tiporeserva'),
(5, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint NOT NULL,
  `app` varchar(255) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `name` varchar(255) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2025-06-29 21:52:27.697166'),
(2, 'contenttypes', '0002_remove_content_type_name', '2025-06-29 21:52:27.737925'),
(3, 'auth', '0001_initial', '2025-06-29 21:52:27.906599'),
(4, 'auth', '0002_alter_permission_name_max_length', '2025-06-29 21:52:27.944582'),
(5, 'auth', '0003_alter_user_email_max_length', '2025-06-29 21:52:27.949122'),
(6, 'auth', '0004_alter_user_username_opts', '2025-06-29 21:52:27.953586'),
(7, 'auth', '0005_alter_user_last_login_null', '2025-06-29 21:52:27.957328'),
(8, 'auth', '0006_require_contenttypes_0002', '2025-06-29 21:52:27.959646'),
(9, 'auth', '0007_alter_validators_add_error_messages', '2025-06-29 21:52:27.963328'),
(10, 'auth', '0008_alter_user_username_max_length', '2025-06-29 21:52:27.966949'),
(11, 'auth', '0009_alter_user_last_name_max_length', '2025-06-29 21:52:27.970679'),
(12, 'auth', '0010_alter_group_name_max_length', '2025-06-29 21:52:27.981253'),
(13, 'auth', '0011_update_proxy_permissions', '2025-06-29 21:52:27.985511'),
(14, 'auth', '0012_alter_user_first_name_max_length', '2025-06-29 21:52:27.989537'),
(15, 'accounts', '0001_initial', '2025-06-29 21:52:28.289557'),
(16, 'admin', '0001_initial', '2025-06-29 21:52:28.379432'),
(17, 'admin', '0002_logentry_remove_auto_add', '2025-06-29 21:52:28.385266'),
(18, 'admin', '0003_logentry_add_action_flag_choices', '2025-06-29 21:52:28.390404'),
(19, 'bars', '0001_initial', '2025-06-29 21:52:28.683885'),
(20, 'events', '0001_initial', '2025-06-29 21:52:28.807166'),
(21, 'reservations', '0001_initial', '2025-06-29 21:52:28.960502'),
(23, 'sessions', '0001_initial', '2025-06-29 21:52:29.095619'),
(24, 'bars', '0002_alter_gestorbar_options_alter_gestorbar_nit_and_more', '2025-07-01 22:05:05.471421'),
(28, 'drinks', '0001_initial', '2025-07-02 00:03:07.301363'),
(29, 'drinks', '0002_alter_bebidabar_options_alter_marca_options_and_more', '2025-07-02 00:03:07.327703'),
(30, 'events', '0002_evento_imagen_evento_alter_evento_estado', '2025-08-01 04:06:20.637594'),
(31, 'drinks', '0003_remove_bebidabar_imagen_url_bebidabar_imagen', '2025-08-03 20:00:22.041878'),
(32, 'reservations', '0002_reserva_sugerencias', '2025-08-09 22:28:33.583010'),
(33, 'reservations', '0003_reservabebida', '2025-08-09 23:56:57.664923'),
(34, 'reservations', '0004_reserva_evento_alter_reserva_estado', '2025-08-12 22:45:41.392864'),
(35, 'reservations', '0005_remove_reserva_hora_llegada', '2025-08-16 00:58:04.061239'),
(36, 'reservations', '0006_alter_tiporeserva_nombre', '2025-08-17 23:36:10.029379'),
(37, 'payments', '0001_initial', '2025-08-17 23:38:07.597695'),
(38, 'payments', '0002_alter_metodopago_options_alter_pago_options_and_more', '2025-08-17 23:38:07.922072'),
(39, 'accounts', '0002_reservador_saldo', '2025-08-26 17:25:24.194824'),
(40, 'reservations', '0007_alter_reserva_estado', '2025-08-26 17:25:24.202622'),
(41, 'reservations', '0007_combined_migration', '2025-08-26 17:40:55.632491');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `session_data` longtext COLLATE utf8mb4_spanish2_ci NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('amgqz4v06m20qya2lsepwfoukkxmike1', '.eJxVjEEOwiAQRe_C2hBgsIBL9z0DmTKDVA0kpV0Z765NutDtf-_9l4i4rSVunZc4k7gI7cTpd5wwPbjuhO5Yb02mVtdlnuSuyIN2OTbi5_Vw_w4K9vKtlQJHk_doVEieCCh78JYzGR504qwR1GDP7GzSGgOSd2CdNQhggiXx_gANbTfX:1ubSTz:tJeSDkRfT9e_qYsyMClGNsbr9y0usriocI3SCjLVnpY', '2025-07-28 23:21:15.370813'),
('b6hc3x72r872iecyt8ev0dvqq5ldu63a', '.eJxVjMEOwiAQRP-FsyGAC0s9evcbCNsFqRpISnsy_rtt0oNe5jDvzbxFiOtSwtrTHCYWF4Hi9NtRHJ-p7oAfsd6bHFtd5onkrsiDdnlrnF7Xw_07KLGXbQ3OasRIg1HMijBlA8qrPBgLJm6J2WrABF6TdU6fM5NC40ET--yz-HwBvI428Q:1uj7zj:zFpd019cC9u2td5-iYygwfuc99bZ_mIIunGPE-BoZoM', '2025-08-19 03:05:43.958396'),
('b8esaammdlw3lwrjq2nh87k31a077shs', '.eJxdjs0OgjAQhN-lZ0MKm7bUo3efoVm6reXHElkIMcZ3FxIO6nW-bybzEg6XObmFw-RaEmdRGXH6Dhv0fcg7oQ7zbSz8mOepbYpdKQ7KxXWkMFwO92cgIaet7UFHK-tSR0-mtEo3UtkYJVjyAZQCT2gxYASSdYwlVWoTtZXWaAkVbKN_Jzkwt2N2fXhuUVMHRrzfaVhhWKfuUeVUmx5KlMZwYvH-ALriTUM:1ur3qb:3WfoBNY6a2ff0HYlNZWnwwWHHydFTmEwL4A-gZloJnA', '2025-09-09 19:17:05.151767'),
('cxpobrtr3i809fh3jdqhm65xat86s3nh', '.eJxdjkEOwiAURO_C2hDaHyjfpXvPQCgfpK2CljapMd7dNulC3c68eZkXM3aeopmLH01H7Mjqhh2-w9a6waetod6mS-Yup2nsWr4hfG8LP2fy19PO_giiLXFdO1ABha5UcNRUKFUrJIYgAMl5kBIcWbTeBiChQ6ioliuoUGCjBNSwSv9OFl9Kl5MZ_HPzL_fcjtMInRYYIvT0iDclFztpVSBF9v4AupdNYA:1ur5vy:m6VIIOLyfYY8o9qP-J7HWNCzrEe54bZSQH2V3squshs', '2025-09-09 21:30:46.055712'),
('fn90vit73jgqx9eg9d5mnnyjnqt6n1u5', '.eJxVjDEOgzAMRe-SuYocrATcsXvPEJk4bmgrkAhMqHcvSAzt-t97fzOR16XEteY5DmKupmnN5XfsOb3yeBB58viYbJrGZR56eyj2pNXeJ8nv2-n-HRSuZa8TBiXoXNAkrSMfevCkCkiSMnqPSZg4s6JAp-qk8bsYCKgNgA2azxcUvTgc:1uo3mu:ndLQ-KEy2l_4bzP99gSdcHkBa0U0VqYiJ1eM2xFLSZQ', '2025-09-01 17:36:52.931281'),
('h84cg024i2wskq4ych9gavmqxd4i44t6', '.eJxdjk0OwiAYRO_C2jSUvxaX7j0DoXxQsAppadXGeHdp0oW6nfdmMi-k9DJ7tWQ7qQDoiEiDDt9hp81g40bgomOfKpPiPIWu2pRqp7k6J7DX0-7-DHidfWkbKpzEbS2cgaaWXHSYS-cwlWAs5Zwa0FJb7Sjg1rkaCC-ikFg2AlNCy-jfyWxzDimqwa4l8i0zPSYskEceRrYaL3t9v41PYIGxWaD3B6iQTOU:1uoBaW:-MA-d7NDcLR3lBZUSOtGnZthUeF_uIP1cGUGmEJcOWU', '2025-09-02 01:56:36.015661'),
('yf4xhinurdye8wuoy20ap00trddjlerz', '.eJxdjssOwiAURP-FtWlui9Di0r3f0FDuRfoIGGij1fjv0qQLdTvnzGRerNXL7NolUWx7ZCdW1ezwHXbajOQ3goP211CY4OfYd8WmFDtNxSUgTefd_RlwOrncNlxaBU0prcG6VEJ2IJS1wBUa4kJwg1pp0pYjNNaWWIksSgWqlsArnkf_TiZKqQ--HWnN0WqPD9f7JeJKzX0JawX6BjBHxGGi-GTvD8heTl8:1uoBV5:xuw14t5PiBZDWyDkMaQf5RFoD8as1lCi-xAANTlpSy8', '2025-09-02 01:50:59.159755');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `drinks_bebidabar`
--

CREATE TABLE `drinks_bebidabar` (
  `id` bigint NOT NULL,
  `mililitros` int NOT NULL,
  `cantidad_botella` int NOT NULL,
  `descripcion` longtext COLLATE utf8mb4_spanish2_ci NOT NULL,
  `precio` decimal(10,2) NOT NULL,
  `disponibilidad` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `bar_id` bigint NOT NULL,
  `marca_id` bigint NOT NULL,
  `imagen` varchar(100) COLLATE utf8mb4_spanish2_ci DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `drinks_bebidabar`
--

INSERT INTO `drinks_bebidabar` (`id`, `mililitros`, `cantidad_botella`, `descripcion`, `precio`, `disponibilidad`, `created_at`, `updated_at`, `bar_id`, `marca_id`, `imagen`) VALUES
(2, 750, 1, 'asdsdsd', 138000.00, 1, '2025-08-03 20:32:55.126684', '2025-08-03 22:54:50.211064', 15, 28, 'drinks_images/images_7.jpeg'),
(3, 2500, 1, 'sdasdsd', 185000.00, 0, '2025-08-03 21:22:23.240002', '2025-08-03 22:52:16.914420', 15, 28, 'drinks_images/images_2.jpeg'),
(4, 175, 6, 'asdsadd', 125000.00, 1, '2025-08-03 21:23:35.902934', '2025-08-03 21:23:35.902949', 15, 136, 'drinks_images/images_5.jpeg'),
(5, 3000, 1, 'asdsd', 220000.00, 1, '2025-08-03 22:45:30.613958', '2025-08-03 22:45:30.613980', 15, 514, 'drinks_images/images_8.jpeg'),
(6, 2500, 1, 'sdsd', 110000.00, 1, '2025-08-03 22:55:36.551612', '2025-08-03 22:55:36.551628', 15, 243, 'drinks_images/images_1.jpeg'),
(7, 175, 1, 'asdsd', 125000.00, 1, '2025-08-04 22:21:15.011144', '2025-08-15 23:40:46.460573', 11, 120, 'drinks_images/images.jpeg'),
(8, 750, 1, 'adsd', 1500000.00, 1, '2025-08-04 22:23:14.405807', '2025-08-15 23:40:49.484065', 11, 34, 'drinks_images/images_3.jpeg'),
(9, 750, 1, 'asdasdasd', 170000.00, 1, '2025-08-09 22:18:44.102569', '2025-08-09 22:18:44.102597', 15, 30, 'drinks_images/logo_1.png'),
(10, 750, 1, 'asdsd', 175000.00, 1, '2025-08-09 22:19:08.586506', '2025-08-09 22:19:08.586527', 15, 33, 'drinks_images/logo_sm.png'),
(11, 1000, 1, 'asdsd', 210000.00, 1, '2025-08-09 22:19:37.926325', '2025-08-09 22:19:37.926345', 15, 250, 'drinks_images/bar7.jpg'),
(12, 1000, 1, 'asdasdsad', 370000.00, 1, '2025-08-09 22:20:54.756372', '2025-08-09 22:20:54.756403', 15, 676, 'drinks_images/bar5.avif'),
(13, 750, 1, 'bedida: xxxxxxxx\r\nse sirve con : xxxxxxxx', 50.00, 1, '2025-08-18 16:01:34.992424', '2025-08-18 17:49:17.033063', 16, 1, 'drinks_images/images_1_u95FzUX.jpeg'),
(14, 1000, 1, 'bedida blablabla\r\nse sirve con blaqblabla', 50.00, 1, '2025-08-18 16:02:06.191463', '2025-08-18 17:49:22.279589', 16, 27, 'drinks_images/images_2_CDwowRA.jpeg'),
(15, 750, 1, 'adsdsdsd\r\nasdasdsd\r\nAdssdasd', 100.00, 1, '2025-08-18 16:02:29.816145', '2025-08-18 17:49:35.034578', 16, 92, 'drinks_images/images_3_VQaIJgA.jpeg'),
(16, 355, 6, 'se sirven 6 botellas de BBC (Bogotá Beer Company)\r\nen un cubetazo', 20.00, 1, '2025-08-18 16:03:53.961349', '2025-08-18 17:49:46.307012', 16, 176, 'drinks_images/images_4.jpeg'),
(17, 750, 1, 'dasdsd\r\nASDSDAD\r\nADSSDSa', 30.00, 1, '2025-08-18 16:04:45.059549', '2025-08-18 17:49:51.402176', 16, 376, 'drinks_images/images_5_suFbWF6.jpeg'),
(18, 500, 1, 'ASDFASDSDASDASDSAD\r\nasdasdasdsa\r\n\r\nasdasdasds', 50.00, 1, '2025-08-18 16:05:14.969415', '2025-08-18 17:49:57.689124', 16, 535, 'drinks_images/images_6.jpeg'),
(19, 750, 1, 'SDFDFDSFDSF\r\nASDASDSAD\r\nasd\r\nsadsa\r\nda', 100.00, 1, '2025-08-18 16:05:42.937180', '2025-08-18 17:50:02.966996', 16, 456, 'drinks_images/images_8_WwWJKwg.jpeg'),
(20, 750, 1, 'ASDASD\r\nasdsad\r\nas\r\ndAS', 100.00, 1, '2025-08-18 16:06:05.150775', '2025-08-18 17:50:07.873832', 16, 673, 'drinks_images/images_7_JGZ6TDS.jpeg'),
(21, 1000, 1, 'ASDASDSADASDas\r\nd\r\nasd\r\nasd\r\nas\r\ndas\r\ndsa', 50.00, 1, '2025-08-18 16:06:29.398224', '2025-08-18 17:50:12.686057', 16, 631, 'drinks_images/images_TlVccNh.jpeg');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `drinks_marca`
--

CREATE TABLE `drinks_marca` (
  `id` bigint NOT NULL,
  `nombre` varchar(100) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `activo` tinyint(1) NOT NULL,
  `tipo_bebida_id` bigint NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `drinks_marca`
--

INSERT INTO `drinks_marca` (`id`, `nombre`, `activo`, `tipo_bebida_id`) VALUES
(1, 'Blanche', 1, 1),
(2, 'Verte', 1, 1),
(3, 'Roja', 1, 1),
(4, 'Azul', 1, 1),
(5, 'Negra', 1, 1),
(6, 'Amarilla', 1, 1),
(7, 'Bohemia', 1, 1),
(8, 'Suiza', 1, 1),
(9, 'Española', 1, 1),
(10, 'Casera', 1, 1),
(11, 'Cannabis', 1, 1),
(12, 'Calavera', 1, 1),
(13, 'Mari Mayans', 1, 1),
(14, 'Le Diable', 1, 1),
(15, 'Pernod', 1, 1),
(16, 'Van Gogh', 1, 1),
(17, 'Hapsburg', 1, 1),
(18, 'Montana', 1, 1),
(19, 'Ferri', 1, 1),
(20, 'Rustic', 1, 1),
(21, 'Fluo', 1, 1),
(22, 'Fairy', 1, 1),
(23, '80 Red', 1, 1),
(24, '80 Green', 1, 1),
(25, '80 Cannabis', 1, 1),
(26, 'Fleur de Lis', 1, 1),
(27, 'Amarillo de Manzanares', 1, 2),
(28, 'Antioqueño', 1, 2),
(29, 'Blanco del Valle', 1, 2),
(30, 'Caucano', 1, 2),
(31, 'Cristal', 1, 2),
(32, 'Doble Anís', 1, 2),
(33, 'Llanero', 1, 2),
(34, 'Néctar', 1, 2),
(35, 'Real', 1, 2),
(36, 'Tapa Roja', 1, 2),
(37, 'Antioqueño Sin Azúcar', 1, 2),
(38, 'Antioqueño Real', 1, 2),
(39, 'Antioqueño Azul', 1, 2),
(40, 'Antioqueño Verde', 1, 2),
(41, 'Antioqueño Rosado', 1, 2),
(42, 'Antioqueño Edición Especial', 1, 2),
(43, 'Néctar Rojo', 1, 2),
(44, 'Néctar Azul', 1, 2),
(45, 'Néctar Verde', 1, 2),
(46, 'Néctar Sin Azúcar', 1, 2),
(47, 'Caucano Sin Azúcar', 1, 2),
(48, 'Blanco del Valle Sin Azúcar', 1, 2),
(49, 'Llanero Sin Azúcar', 1, 2),
(50, 'Cristal Sin Azúcar', 1, 2),
(51, 'Real Sin Azúcar', 1, 2),
(52, 'Tapa Roja Sin Azúcar', 1, 2),
(53, 'Amarillo Sin Azúcar', 1, 2),
(54, 'Mil Demonios', 1, 2),
(55, 'Tres Esquinas', 1, 2),
(56, 'Platino', 1, 2),
(57, 'Superior', 1, 2),
(58, 'El Gran Llanero', 1, 2),
(59, 'El Dorado', 1, 2),
(60, 'El Llanerazo', 1, 2),
(61, 'El Indio', 1, 2),
(62, 'El Emperador', 1, 2),
(63, 'Verde', 1, 3),
(64, 'Estrellado', 1, 3),
(65, 'Japonés', 1, 3),
(66, 'de Florencia', 1, 3),
(67, 'Dulce', 1, 3),
(68, 'Seco', 1, 3),
(69, 'Matalahúva', 1, 3),
(70, 'de Hierbas', 1, 3),
(71, 'de Licor', 1, 3),
(72, 'del Mono', 1, 3),
(73, 'Castellana', 1, 3),
(74, 'Chinchón', 1, 3),
(75, 'Marie Brizard', 1, 3),
(76, 'Sambuca', 1, 3),
(77, 'Ricard', 1, 3),
(78, 'Ouzo', 1, 3),
(79, 'Pastis', 1, 3),
(80, 'Pernod', 1, 3),
(81, 'Raki', 1, 3),
(82, 'Arak', 1, 3),
(83, 'Molinari', 1, 3),
(84, 'Cristal', 1, 3),
(85, 'Dulcinea', 1, 3),
(86, 'Las Cadenas', 1, 3),
(87, 'La Asturiana', 1, 3),
(88, 'El Mono Seco', 1, 3),
(89, 'El Mono Dulce', 1, 3),
(90, 'La Castellana Dulce', 1, 3),
(91, 'La Castellana Seco', 1, 3),
(92, 'Armagnac', 1, 4),
(93, 'Asbach Uralt', 1, 4),
(94, 'Brandy de Jerez', 1, 4),
(95, 'Carlos I', 1, 4),
(96, 'Cardenal Mendoza', 1, 4),
(97, 'Cognac', 1, 4),
(98, 'Courvoisier', 1, 4),
(99, 'Delamain', 1, 4),
(100, 'Fundador', 1, 4),
(101, 'Gran Duque de Alba', 1, 4),
(102, 'Hennessy', 1, 4),
(103, 'Lepanto', 1, 4),
(104, 'Martell', 1, 4),
(105, 'Metaxa', 1, 4),
(106, 'Napoleón', 1, 4),
(107, 'Osborne', 1, 4),
(108, 'Pisco', 1, 4),
(109, 'Raynal', 1, 4),
(110, 'Remy Martin', 1, 4),
(111, 'Soberano', 1, 4),
(112, 'St-Rémy', 1, 4),
(113, 'Torres 10', 1, 4),
(114, 'Torres 15', 1, 4),
(115, 'Torres 20', 1, 4),
(116, 'Vecchia Romagna', 1, 4),
(117, 'Veterano', 1, 4),
(118, 'Weinbrand', 1, 4),
(119, 'XO Brandy', 1, 4),
(120, 'Aguila', 1, 5),
(121, 'Aguila Light', 1, 5),
(122, 'Amstel', 1, 5),
(123, 'Andina', 1, 5),
(124, 'Apóstol', 1, 5),
(125, 'Baltika', 1, 5),
(126, 'Bavaria 0.0', 1, 5),
(127, 'BBC (Bogotá Beer Company)', 1, 5),
(128, 'BBC Candelaria Clásica', 1, 5),
(129, 'BBC Chapinero Porter', 1, 5),
(130, 'BBC Monserrate Roja', 1, 5),
(131, 'Beck’s', 1, 5),
(132, 'Bohemia', 1, 5),
(133, 'Bud Light', 1, 5),
(134, 'Budweiser', 1, 5),
(135, 'Carlsberg', 1, 5),
(136, 'Club Colombia', 1, 5),
(137, 'Club Colombia Negra', 1, 5),
(138, 'Club Colombia Roja', 1, 5),
(139, 'Coors Light', 1, 5),
(140, 'Corona', 1, 5),
(141, 'Costeña', 1, 5),
(142, 'Cusqueña', 1, 5),
(143, 'Delirium Tremens', 1, 5),
(144, 'Erdinger', 1, 5),
(145, 'Estrella Galicia', 1, 5),
(146, 'Guinness', 1, 5),
(147, 'Heineken', 1, 5),
(148, 'Hoegaarden', 1, 5),
(149, 'Kilimanjaro', 1, 5),
(150, 'La Blanca', 1, 5),
(151, 'La Negra', 1, 5),
(152, 'La Roja', 1, 5),
(153, 'Leffe', 1, 5),
(154, 'Mahou', 1, 5),
(155, 'Miller', 1, 5),
(156, 'Modelo', 1, 5),
(157, 'Paulaner', 1, 5),
(158, 'Peroni', 1, 5),
(159, 'Pilsen', 1, 5),
(160, 'Poker', 1, 5),
(161, 'Sapporo', 1, 5),
(162, 'Sierra Blanca', 1, 5),
(163, 'Sol', 1, 5),
(164, 'Stella Artois', 1, 5),
(165, 'Tecate', 1, 5),
(166, 'Tres Cordilleras', 1, 5),
(167, 'Tsingtao', 1, 5),
(168, 'Tuborg', 1, 5),
(169, 'Aguila', 1, 6),
(170, 'Aguila Light', 1, 6),
(171, 'Amstel', 1, 6),
(172, 'Andina', 1, 6),
(173, 'Apóstol', 1, 6),
(174, 'Baltika', 1, 6),
(175, 'Bavaria 0.0', 1, 6),
(176, 'BBC (Bogotá Beer Company)', 1, 6),
(177, 'BBC Candelaria Clásica', 1, 6),
(178, 'BBC Chapinero Porter', 1, 6),
(179, 'BBC Monserrate Roja', 1, 6),
(180, 'Beck’s', 1, 6),
(181, 'Bohemia', 1, 6),
(182, 'Bud Light', 1, 6),
(183, 'Budweiser', 1, 6),
(184, 'Carlsberg', 1, 6),
(185, 'Club Colombia', 1, 6),
(186, 'Club Colombia Negra', 1, 6),
(187, 'Club Colombia Roja', 1, 6),
(188, 'Coors Light', 1, 6),
(189, 'Corona', 1, 6),
(190, 'Costeña', 1, 6),
(191, 'Cusqueña', 1, 6),
(192, 'Delirium Tremens', 1, 6),
(193, 'Erdinger', 1, 6),
(194, 'Estrella Galicia', 1, 6),
(195, 'Guinness', 1, 6),
(196, 'Heineken', 1, 6),
(197, 'Hoegaarden', 1, 6),
(198, 'Kilimanjaro', 1, 6),
(199, 'La Blanca', 1, 6),
(200, 'La Negra', 1, 6),
(201, 'La Roja', 1, 6),
(202, 'Leffe', 1, 6),
(203, 'Mahou', 1, 6),
(204, 'Miller', 1, 6),
(205, 'Modelo', 1, 6),
(206, 'Paulaner', 1, 6),
(207, 'Peroni', 1, 6),
(208, 'Pilsen', 1, 6),
(209, 'Poker', 1, 6),
(210, 'Sapporo', 1, 6),
(211, 'Sierra Blanca', 1, 6),
(212, 'Sol', 1, 6),
(213, 'Stella Artois', 1, 6),
(214, 'Tecate', 1, 6),
(215, 'Tres Cordilleras', 1, 6),
(216, 'Tsingtao', 1, 6),
(217, 'Tuborg', 1, 6),
(218, 'Baileys Original Irish Cream', 1, 7),
(219, 'Baileys Salted Caramel', 1, 7),
(220, 'Baileys Espresso Crème', 1, 7),
(221, 'Baileys Strawberries & Cream', 1, 7),
(222, 'Baileys Red Velvet', 1, 7),
(223, 'Baileys Apple Pie', 1, 7),
(224, 'Baileys Chocolate Cherry', 1, 7),
(225, 'Baileys Colada', 1, 7),
(226, 'Baileys Vanilla Cinnamon', 1, 7),
(227, 'Baileys S’mores', 1, 7),
(228, 'Baileys Birthday Cake', 1, 7),
(229, 'Carolans Irish Cream', 1, 7),
(230, 'Emmets Irish Cream', 1, 7),
(231, 'Ryny s Irish Cream', 1, 7),
(232, 'Saint Brendan’s Irish Cream', 1, 7),
(233, 'Five Farms Irish Cream', 1, 7),
(234, 'Kerrygold Irish Cream', 1, 7),
(235, 'O Mara s Irish Cream', 1, 7),
(236, 'Merrys Irish Cream', 1, 7),
(237, 'Coole Swan', 1, 7),
(238, 'McCormick Irish Cream', 1, 7),
(239, 'Shanky s Whip', 1, 7),
(240, 'The Whistler Irish Cream', 1, 7),
(241, 'Dubliner Irish Cream Liqueur', 1, 7),
(242, 'Aviation American Gin', 1, 8),
(243, 'Beefeater', 1, 8),
(244, 'Bloom', 1, 8),
(245, 'Bombay Sapphire', 1, 8),
(246, 'Boodles', 1, 8),
(247, 'Brockmans', 1, 8),
(248, 'Bulldog', 1, 8),
(249, 'Citadelle', 1, 8),
(250, 'Fords Gin', 1, 8),
(251, 'Gordon’s', 1, 8),
(252, 'Hendrick’s', 1, 8),
(253, 'Jodhpur', 1, 8),
(254, 'Larios', 1, 8),
(255, 'Le Tribute', 1, 8),
(256, 'London Hill', 1, 8),
(257, 'Martin Miller’s', 1, 8),
(258, 'Monkey 47', 1, 8),
(259, 'No. 3 London Dry', 1, 8),
(260, 'Oxley', 1, 8),
(261, 'Plymouth', 1, 8),
(262, 'Puerto de Indias', 1, 8),
(263, 'Roku', 1, 8),
(264, 'Seagram’s', 1, 8),
(265, 'Sipsmith', 1, 8),
(266, 'Tanqueray', 1, 8),
(267, 'The Botanist', 1, 8),
(268, 'The London No.1', 1, 8),
(269, 'Whitley Neill', 1, 8),
(270, 'Original', 1, 9),
(271, 'Cold Brew Coffee', 1, 9),
(272, 'Manifest', 1, 9),
(273, 'Scharf', 1, 9),
(274, 'Ice Cold Shot', 1, 9),
(275, 'Miniatures', 1, 9),
(276, '56 Herbs', 1, 9),
(277, 'Spice (Edición limitada)', 1, 9),
(278, 'Hunter’s Edition', 1, 9),
(279, 'Black Edition', 1, 9),
(280, 'Skull Edition', 1, 9),
(281, 'Save the Night Edition', 1, 9),
(282, 'Deer Bottle', 1, 9),
(283, 'x Mast Edition', 1, 9),
(284, 'x FC St. Pauli Edition', 1, 9),
(285, 'x Streetwear Limited', 1, 9),
(286, 'x Skateboard Edition', 1, 9),
(287, 'x Music Festival Edition', 1, 9),
(288, 'Kahlúa', 1, 10),
(289, 'Tía María', 1, 10),
(290, 'Sheridan’s', 1, 10),
(291, 'Patrón XO Café', 1, 10),
(292, 'Mr. Black', 1, 10),
(293, 'Borghetti', 1, 10),
(294, 'Copa de Oro', 1, 10),
(295, 'Kamora', 1, 10),
(296, 'St. George NOLA Coffee Liqueur', 1, 10),
(297, 'Firelit Coffee Liqueur', 1, 10),
(298, 'Starbucks Coffee Liqueur', 1, 10),
(299, 'Somrus Coffee Cream Liqueur', 1, 10),
(300, 'Carolans Cold Brew', 1, 10),
(301, 'Baileys Espresso Crème', 1, 10),
(302, 'Jägermeister Cold Brew Coffee', 1, 10),
(303, 'Cazcabel Coffee Tequila', 1, 10),
(304, 'Licor 43 Baristo', 1, 10),
(305, 'Rebel Yell Root Beer & Coffee', 1, 10),
(306, 'Mozart Coffee Chocolate Cream', 1, 10),
(307, 'De Kuyper Crème de Café', 1, 10),
(308, 'Bols Coffee Liqueur', 1, 10),
(309, 'Galliano Ristretto', 1, 10),
(310, 'Kova Coffee Liqueur', 1, 10),
(311, 'Don Juan Coffee Liqueur', 1, 10),
(312, 'Café Rica', 1, 10),
(313, 'Kaloroso', 1, 10),
(314, 'Café Lolita', 1, 10),
(315, 'Café Granizado', 1, 10),
(316, 'Licor de Café Casero (artesanal)', 1, 10),
(317, 'Licor de Café con Ron', 1, 10),
(318, 'Licor de Café con Tequila', 1, 10),
(319, 'Licor de Café con Vodka', 1, 10),
(320, 'Licor de Café con Brandy', 1, 10),
(321, 'Amaro', 1, 11),
(322, 'Amaro Averna', 1, 11),
(323, 'Amaro Montenegro', 1, 11),
(324, 'Amaro Ramazzotti', 1, 11),
(325, 'Amaro Lucano', 1, 11),
(326, 'Amaro Nonino', 1, 11),
(327, 'Amaro del Capo', 1, 11),
(328, 'Amaro Braulio', 1, 11),
(329, 'Amaro Sibilla', 1, 11),
(330, 'Amaro Tosolini', 1, 11),
(331, 'Amaro Meletti', 1, 11),
(332, 'Amaro Santa Maria al Monte', 1, 11),
(333, 'Bénédictine', 1, 11),
(334, 'Beirão', 1, 11),
(335, 'Chartreuse Verde', 1, 11),
(336, 'Chartreuse Amarillo', 1, 11),
(337, 'Drambuie', 1, 11),
(338, 'Fernet-Branca', 1, 11),
(339, 'Fernet 1882', 1, 11),
(340, 'Fernet Vittone', 1, 11),
(341, 'Fernet Luxardo', 1, 11),
(342, 'Fernet Cinzano', 1, 11),
(343, 'Fernet Capri', 1, 11),
(344, 'Fernet Ramazzotti', 1, 11),
(345, 'Gammel Dansk', 1, 11),
(346, 'Goldwasser', 1, 11),
(347, 'Herbero', 1, 11),
(348, 'Jägermeister', 1, 11),
(349, 'Killepitsch', 1, 11),
(350, 'Kuemmerling', 1, 11),
(351, 'Licor 43', 1, 11),
(352, 'Licor de Hierbas Ruavieja', 1, 11),
(353, 'Licor de Hierbas de Galicia', 1, 11),
(354, 'Mastika', 1, 11),
(355, 'Raki', 1, 11),
(356, 'Riga Black Balsam', 1, 11),
(357, 'Schierker Feuerstein', 1, 11),
(358, 'Schwartzhog', 1, 11),
(359, 'Strega', 1, 11),
(360, 'Suze', 1, 11),
(361, 'Unicum', 1, 11),
(362, 'Underberg', 1, 11),
(363, 'Wurzelpeter', 1, 11),
(364, 'Zirbenschnaps', 1, 11),
(365, 'Joven', 1, 12),
(366, 'Reposado', 1, 12),
(367, 'Añejo', 1, 12),
(368, 'Madurado en Vidrio', 1, 12),
(369, 'Artesanal', 1, 12),
(370, 'Ancestral', 1, 12),
(371, 'Industrial', 1, 12),
(372, 'de Pechuga', 1, 12),
(373, 'Abocado', 1, 12),
(374, 'Minero', 1, 12),
(375, 'con Gusano', 1, 12),
(376, 'Tobalá', 1, 12),
(377, 'Espadín', 1, 12),
(378, 'Madrecuixe', 1, 12),
(379, 'Tepeztate', 1, 12),
(380, 'Cuishe', 1, 12),
(381, 'Arroqueño', 1, 12),
(382, 'Mexicano', 1, 12),
(383, 'Sierra Negra', 1, 12),
(384, 'Papalometl', 1, 12),
(385, 'Ensamble', 1, 12),
(386, '100% Agave', 1, 12),
(387, '80/20', 1, 12),
(388, 'Montelobos', 1, 12),
(389, 'Alipús', 1, 12),
(390, 'Del Maguey', 1, 12),
(391, 'Amores', 1, 12),
(392, 'Bruxo', 1, 12),
(393, 'Real Minero', 1, 12),
(394, 'Los Danzantes', 1, 12),
(395, 'Unión', 1, 12),
(396, 'Ilegal', 1, 12),
(397, 'El Silencio', 1, 12),
(398, 'Rey Campero', 1, 12),
(399, 'Vago', 1, 12),
(400, 'Marca Negra', 1, 12),
(401, 'Pierde Almas', 1, 12),
(402, 'Santo Gusano', 1, 12),
(403, '400 Conejos', 1, 12),
(404, 'Puro Quebranta', 1, 13),
(405, 'Puro Negra Criolla', 1, 13),
(406, 'Puro Mollar', 1, 13),
(407, 'Puro Uvina', 1, 13),
(408, 'Puro Italia', 1, 13),
(409, 'Puro Torontel', 1, 13),
(410, 'Puro Moscatel', 1, 13),
(411, 'Puro Albilla', 1, 13),
(412, 'Mosto Verde Quebranta', 1, 13),
(413, 'Mosto Verde Negra Criolla', 1, 13),
(414, 'Mosto Verde Mollar', 1, 13),
(415, 'Mosto Verde Uvina', 1, 13),
(416, 'Mosto Verde Italia', 1, 13),
(417, 'Mosto Verde Torontel', 1, 13),
(418, 'Mosto Verde Moscatel', 1, 13),
(419, 'Mosto Verde Albilla', 1, 13),
(420, 'Acholado', 1, 13),
(421, 'Acholado Mosto Verde', 1, 13),
(422, 'Aromático Italia', 1, 13),
(423, 'Aromático Torontel', 1, 13),
(424, 'Aromático Moscatel', 1, 13),
(425, 'Aromático Albilla', 1, 13),
(426, 'Artesanal', 1, 13),
(427, 'Industrial', 1, 13),
(428, 'Premium', 1, 13),
(429, 'Reservado', 1, 13),
(430, 'Edición Limitada', 1, 13),
(431, 'Quebranta Envejecido', 1, 13),
(432, 'Uvina de Lunahuaná', 1, 13),
(433, 'de Ica', 1, 13),
(434, 'de Moquegua', 1, 13),
(435, 'de Arequipa', 1, 13),
(436, 'de Lima', 1, 13),
(437, 'de Tacna', 1, 13),
(438, 'Appleton Estate', 1, 14),
(439, 'Bacardi', 1, 14),
(440, 'Barceló', 1, 14),
(441, 'Brugal', 1, 14),
(442, 'Captain Morgan', 1, 14),
(443, 'Cartavio', 1, 14),
(444, 'Centenario', 1, 14),
(445, 'Dictador', 1, 14),
(446, 'Diplomático', 1, 14),
(447, 'Don Q', 1, 14),
(448, 'El Dorado', 1, 14),
(449, 'Flor de Caña', 1, 14),
(450, 'Havana Club', 1, 14),
(451, 'La Hechicera', 1, 14),
(452, 'Malibu', 1, 14),
(453, 'Matusalem', 1, 14),
(454, 'Mount Gay', 1, 14),
(455, 'Pampero', 1, 14),
(456, 'Pyrat', 1, 14),
(457, 'Ron Abuelo', 1, 14),
(458, 'Ron Botran', 1, 14),
(459, 'Ron Caribe', 1, 14),
(460, 'Ron Medellin', 1, 14),
(461, 'Ron Miel', 1, 14),
(462, 'Ron Montero', 1, 14),
(463, 'Ron Mulata', 1, 14),
(464, 'Ron Parce', 1, 14),
(465, 'Ron Santa Teresa', 1, 14),
(466, 'Ron SantaFe', 1, 14),
(467, 'Ron Viejo de Caldas', 1, 14),
(468, 'Sailor Jerry', 1, 14),
(469, 'Zacapa', 1, 14),
(470, 'Junmai', 1, 15),
(471, 'Junmai Ginjo', 1, 15),
(472, 'Junmai Daiginjo', 1, 15),
(473, 'Honjozo', 1, 15),
(474, 'Ginjo', 1, 15),
(475, 'Daiginjo', 1, 15),
(476, 'Tokubetsu Junmai', 1, 15),
(477, 'Tokubetsu Honjozo', 1, 15),
(478, 'Namazake', 1, 15),
(479, 'Nigori', 1, 15),
(480, 'Genshu', 1, 15),
(481, 'Koshu', 1, 15),
(482, 'Taruzake', 1, 15),
(483, 'Kijoshu', 1, 15),
(484, 'Sparkling Sake', 1, 15),
(485, 'Kimoto', 1, 15),
(486, 'Yamahai', 1, 15),
(487, 'Bodaimoto', 1, 15),
(488, 'Sokujo', 1, 15),
(489, 'Murouka', 1, 15),
(490, 'Doburoku', 1, 15),
(491, 'Shiboritate', 1, 15),
(492, 'Arabashiri', 1, 15),
(493, 'Origarami', 1, 15),
(494, 'Umeshu (Sake con ciruela)', 1, 15),
(495, 'Sake con Oro (Kinpaku)', 1, 15),
(496, 'Sake de arroz rojo (Akamai Sake)', 1, 15),
(497, 'Sake de arroz negro (Kuromai Sake)', 1, 15),
(498, 'Natural', 1, 16),
(499, 'Espumosa', 1, 16),
(500, 'Brut', 1, 16),
(501, 'Dulce', 1, 16),
(502, 'Semi-seca', 1, 16),
(503, 'Gasificada', 1, 16),
(504, 'Artesanal', 1, 16),
(505, 'Industrial', 1, 16),
(506, 'de Hielo', 1, 16),
(507, 'de Pera (Poiré)', 1, 16),
(508, 'Rosada', 1, 16),
(509, 'Asturiana', 1, 16),
(510, 'Vasca', 1, 16),
(511, 'Inglesa', 1, 16),
(512, 'Francesa', 1, 16),
(513, 'Americana', 1, 16),
(514, 'Alemana', 1, 16),
(515, 'Irlandesa', 1, 16),
(516, 'de Manzana Roja', 1, 16),
(517, 'de Manzana Verde', 1, 16),
(518, 'con Frutas Rojas', 1, 16),
(519, 'con Especias', 1, 16),
(520, 'con Miel', 1, 16),
(521, 'con Canela', 1, 16),
(522, 'con Jengibre', 1, 16),
(523, 'con Lúpulo', 1, 16),
(524, 'Orgánica', 1, 16),
(525, 'Sin Alcohol', 1, 16),
(526, 'Premium', 1, 16),
(527, 'Edición Limitada', 1, 16),
(528, '1800', 1, 17),
(529, 'Arette', 1, 17),
(530, 'Avión', 1, 17),
(531, 'Cazadores', 1, 17),
(532, 'Casa Dragones', 1, 17),
(533, 'Casa Noble', 1, 17),
(534, 'Cenote', 1, 17),
(535, 'Clase Azul', 1, 17),
(536, 'Corralejo', 1, 17),
(537, 'Don Julio', 1, 17),
(538, 'El Jimador', 1, 17),
(539, 'El Tesoro', 1, 17),
(540, 'Espolon', 1, 17),
(541, 'Fortaleza', 1, 17),
(542, 'Gran Centenario', 1, 17),
(543, 'Herradura', 1, 17),
(544, 'Jose Cuervo', 1, 17),
(545, 'Milagro', 1, 17),
(546, 'Ocho', 1, 17),
(547, 'Olmeca', 1, 17),
(548, 'Patrón', 1, 17),
(549, 'San Matías', 1, 17),
(550, 'Sauza', 1, 17),
(551, 'Siete Leguas', 1, 17),
(552, 'Tequila Aha Toro', 1, 17),
(553, 'Tequila Ocho', 1, 17),
(554, 'Tres Generaciones', 1, 17),
(555, 'Rojo (Rosso)', 1, 18),
(556, 'Blanco (Bianco)', 1, 18),
(557, 'Seco (Dry)', 1, 18),
(558, 'Rosado', 1, 18),
(559, 'Extra Dry', 1, 18),
(560, 'Dulce', 1, 18),
(561, 'Amargo', 1, 18),
(562, 'Reserva', 1, 18),
(563, 'Vintage', 1, 18),
(564, 'Artesanal', 1, 18),
(565, 'Italiano', 1, 18),
(566, 'Francés', 1, 18),
(567, 'Español', 1, 18),
(568, 'de Reus', 1, 18),
(569, 'de Jerez', 1, 18),
(570, 'de Autor', 1, 18),
(571, 'con Hierbas', 1, 18),
(572, 'con Especias', 1, 18),
(573, 'con Frutas', 1, 18),
(574, 'con Cítricos', 1, 18),
(575, 'con Café', 1, 18),
(576, 'con Trufa', 1, 18),
(577, 'con Vainilla', 1, 18),
(578, 'con Chocolate', 1, 18),
(579, 'con Miel', 1, 18),
(580, 'con Flor de Saúco', 1, 18),
(581, 'con Ajenjo', 1, 18),
(582, 'con Canela', 1, 18),
(583, 'con Clavo', 1, 18),
(584, 'con Cardamomo', 1, 18),
(585, 'con Lúpulo', 1, 18),
(586, 'Espumoso', 1, 18),
(587, 'Sin Alcohol', 1, 18),
(588, 'Premium', 1, 18),
(589, 'Edición Limitada', 1, 18),
(590, 'Alamos', 1, 19),
(591, 'Antinori', 1, 19),
(592, 'Barefoot', 1, 19),
(593, 'Barón de Ley', 1, 19),
(594, 'Beringer', 1, 19),
(595, 'Campo Viejo', 1, 19),
(596, 'Casillero del Diablo', 1, 19),
(597, 'Catena Zapata', 1, 19),
(598, 'Cosecha Tarapacá', 1, 19),
(599, 'Concha y Toro', 1, 19),
(600, 'Don Simón', 1, 19),
(601, 'Emilio Moro', 1, 19),
(602, 'Faustino', 1, 19),
(603, 'Finca Las Moras', 1, 19),
(604, 'Frontera', 1, 19),
(605, 'Freixenet', 1, 19),
(606, 'Gato Negro', 1, 19),
(607, 'JP Chenet', 1, 19),
(608, 'La Cetto', 1, 19),
(609, 'Las Moras', 1, 19),
(610, 'Luis Felipe Edwards', 1, 19),
(611, 'Marqués de Cáceres', 1, 19),
(612, 'Marqués de Riscal', 1, 19),
(613, 'Montes Alpha', 1, 19),
(614, 'Navarro Correas', 1, 19),
(615, 'Norton', 1, 19),
(616, 'Penfolds', 1, 19),
(617, 'Ramón Bilbao', 1, 19),
(618, 'Robert Mondavi', 1, 19),
(619, 'Santa Carolina', 1, 19),
(620, 'Santa Helena', 1, 19),
(621, 'Santa Rita', 1, 19),
(622, 'Torres', 1, 19),
(623, 'Trapiche', 1, 19),
(624, 'Undurraga', 1, 19),
(625, 'Valdivieso', 1, 19),
(626, 'Viña Maipo', 1, 19),
(627, 'Viña San Pedro', 1, 19),
(628, 'Yellow Tail', 1, 19),
(629, 'Absolut', 1, 20),
(630, 'Beluga', 1, 20),
(631, 'Belvedere', 1, 20),
(632, 'Ciroc', 1, 20),
(633, 'Crystal Head', 1, 20),
(634, 'Eristoff', 1, 20),
(635, 'Finlandia', 1, 20),
(636, 'Grey Goose', 1, 20),
(637, 'Ketel One', 1, 20),
(638, 'Moskovskaya', 1, 20),
(639, 'Nemiroff', 1, 20),
(640, 'Poland Spring', 1, 20),
(641, 'Russian Standard', 1, 20),
(642, 'Skyy', 1, 20),
(643, 'Smirnoff', 1, 20),
(644, 'Stolichnaya', 1, 20),
(645, 'Three Olives', 1, 20),
(646, 'Tito’s Handmade', 1, 20),
(647, 'Vladivar', 1, 20),
(648, 'Zubrowka', 1, 20),
(649, '42 Below', 1, 20),
(650, 'Arctic', 1, 20),
(651, 'Belenkaya', 1, 20),
(652, 'Cracovia', 1, 20),
(653, 'Danzka', 1, 20),
(654, 'Green Mark', 1, 20),
(655, 'Krolewska', 1, 20),
(656, 'Luksusowa', 1, 20),
(657, 'Monopolowa', 1, 20),
(658, 'Neft', 1, 20),
(659, 'Parliament', 1, 20),
(660, 'Reyka', 1, 20),
(661, 'Royal Dragon', 1, 20),
(662, 'Shustoff', 1, 20),
(663, 'Soplica', 1, 20),
(664, 'Tovaritch!', 1, 20),
(665, 'Wyborowa', 1, 20),
(666, 'Aberfeldy', 1, 21),
(667, 'Aberlour', 1, 21),
(668, 'Ardbeg', 1, 21),
(669, 'Ballantine’s', 1, 21),
(670, 'BenRiach', 1, 21),
(671, 'Black Label', 1, 21),
(672, 'Blue Label', 1, 21),
(673, 'Buchanan’s', 1, 21),
(674, 'Bushmills', 1, 21),
(675, 'Canadian Club', 1, 21),
(676, 'Chivas Regal', 1, 21),
(677, 'Clynelish', 1, 21),
(678, 'Crown Royal', 1, 21),
(679, 'Cutty Sark', 1, 21),
(680, 'Dalmore', 1, 21),
(681, 'Dalwhinnie', 1, 21),
(682, 'Dewar’s', 1, 21),
(683, 'Double Black', 1, 21),
(684, 'Glen Grant', 1, 21),
(685, 'Glen Moray', 1, 21),
(686, 'GlenDronach', 1, 21),
(687, 'Glenfiddich', 1, 21),
(688, 'Glenlivet', 1, 21),
(689, 'Glenmorangie', 1, 21),
(690, 'Gold Label Reserve', 1, 21),
(691, 'Grant’s', 1, 21),
(692, 'Highland Park', 1, 21),
(693, 'Isle of Jura', 1, 21),
(694, 'Jack Daniel’s', 1, 21),
(695, 'Jameson', 1, 21),
(696, 'J&B', 1, 21),
(697, 'Jim Beam', 1, 21),
(698, 'Johnnie Walker', 1, 21),
(699, 'Lagavulin', 1, 21),
(700, 'Laphroaig', 1, 21),
(701, 'Maker’s Mark', 1, 21),
(702, 'Monkey Shoulder', 1, 21),
(703, 'Oban', 1, 21),
(704, 'Old Parr', 1, 21),
(705, 'Red Label', 1, 21),
(706, 'Something Special', 1, 21),
(707, 'Talisker', 1, 21),
(708, 'The Balvenie', 1, 21),
(709, 'The Famous Grouse', 1, 21),
(710, 'The Glenlivet', 1, 21),
(711, 'The Glenrothes', 1, 21),
(712, 'The Macallan', 1, 21),
(713, 'Tullamore D.E.W.', 1, 21),
(714, 'Yamazaki', 1, 21);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `drinks_tipobebida`
--

CREATE TABLE `drinks_tipobebida` (
  `id` bigint NOT NULL,
  `nombre` varchar(100) COLLATE utf8mb4_spanish2_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `drinks_tipobebida`
--

INSERT INTO `drinks_tipobebida` (`id`, `nombre`) VALUES
(1, 'Absenta'),
(2, 'Aguardiente'),
(3, 'Anís'),
(4, 'Brandy'),
(5, 'Cerveza'),
(7, 'Crema irlandesa'),
(6, 'Cubetazo'),
(8, 'Ginebra'),
(9, 'Jägermeister'),
(10, 'Licor de café'),
(11, 'Licor de hierbas'),
(12, 'Mezcal'),
(13, 'Pisco'),
(14, 'Ron'),
(15, 'Sake'),
(16, 'Sidra'),
(17, 'Tequila'),
(18, 'Vermouth'),
(19, 'Vino'),
(20, 'Vodka'),
(21, 'Whisky');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `events_categoriaevento`
--

CREATE TABLE `events_categoriaevento` (
  `id` bigint NOT NULL,
  `nombre` varchar(100) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `descripcion` longtext COLLATE utf8mb4_spanish2_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `events_categoriaevento`
--

INSERT INTO `events_categoriaevento` (`id`, `nombre`, `descripcion`) VALUES
(1, 'Chiva rumbera', 'Evento que inicia en el bar y continúa en una chiva con música y recorrido.'),
(2, 'Conciertos en vivo', 'Presentaciones musicales con artistas o bandas en directo.'),
(3, 'DJ sets', 'Presentaciones musicales por DJs con mezclas en vivo.'),
(4, 'Eventos benéficos', 'Actividades organizadas con propósito solidario o comunitario.'),
(5, 'Fiesta de comedia + rumba', 'Presentaciones de comedia en vivo con un comediante en escena.'),
(6, 'Fiesta de Guaracha', 'Noche dedicada a la guaracha con ambientación acorde.'),
(7, 'Influencers nights', 'Encuentros con creadores de contenido, transmisiones en vivo y dinámicas.'),
(8, 'Fiesta de lanzamiento', 'Presentación de productos, marcas o campañas con DJs y promociones.'),
(9, 'Fiesta de maridaje', 'Degustación de bebidas (cervezas, vinos, cócteles) combinadas con platos gourmet.'),
(10, 'Fiesta de reggaetón old school', 'Noche dedicada a los clásicos del reggaetón con ambientación urbana.'),
(11, 'Fiesta de salsa y bachata', 'Clases y baile libre con música latina en vivo o DJs especializados.'),
(12, 'Fiesta de talentos locales', 'Espacio para cantantes, bailarines o artistas emergentes de la zona.'),
(13, 'Fiesta temática retro', 'Eventos ambientados en décadas como los 70s, 80s o 90s, con música y vestuario.'),
(14, 'Fiestas de disfraces', 'Eventos temáticos donde los asistentes visten disfraces.'),
(15, 'Jam sessions', 'Encuentros musicales informales donde los músicos improvisan.'),
(16, 'Karaoke nights', 'Noches de karaoke para que los asistentes canten sus canciones favoritas.'),
(17, 'Ladies night', 'Eventos con promociones especiales dirigidos al público femenino.'),
(18, 'Speed dating', 'Citas rápidas para solteros o encuentros.'),
(19, 'Stand-up comedy', 'Stand-up comedy seguido de fiesta con DJ o música en vivo.'),
(20, 'Transmisión de partidos', 'Eventos donde se proyectan partidos de fútbol u otros deportes en vivo.'),
(21, 'Trivia night', 'Noches de preguntas y respuestas para grupos de amigos o equipos.'),
(22, 'Otro', '');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `events_evento`
--

CREATE TABLE `events_evento` (
  `id` bigint NOT NULL,
  `nombre` varchar(255) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `descripcion` longtext COLLATE utf8mb4_spanish2_ci NOT NULL,
  `fecha_inicio` datetime(6) NOT NULL,
  `fecha_fin` datetime(6) NOT NULL,
  `capacidad` int NOT NULL,
  `precio_entrada` decimal(10,2) NOT NULL,
  `estado` varchar(20) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `fecha_creacion` datetime(6) NOT NULL,
  `fecha_actualizacion` datetime(6) NOT NULL,
  `bar_id` bigint NOT NULL,
  `categoria_id` bigint NOT NULL,
  `imagen_evento` varchar(100) COLLATE utf8mb4_spanish2_ci DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `events_evento`
--

INSERT INTO `events_evento` (`id`, `nombre`, `descripcion`, `fecha_inicio`, `fecha_fin`, `capacidad`, `precio_entrada`, `estado`, `fecha_creacion`, `fecha_actualizacion`, `bar_id`, `categoria_id`, `imagen_evento`) VALUES
(1, 'Chiva Loca', 'asdasdsd', '2025-09-14 02:00:00.000000', '2025-10-12 02:00:00.000000', 100, 10000.00, 'ACTIVO', '2025-08-01 02:57:32.618403', '2025-08-05 01:25:47.537024', 11, 1, 'eventos/bar111/chiva_loca_20250802_175139.png'),
(2, 'Dj jajas', 'asdasdsd', '2025-08-17 02:00:00.000000', '2025-08-25 02:00:00.000000', 100, 11000.00, 'ACTIVO', '2025-08-01 03:01:06.912760', '2025-08-05 02:56:51.696669', 11, 3, 'eventos/bar111/dj_jajas_20250801_043649.png'),
(3, 'Guaracha a lo que marca', 'dfsfsdsa', '2025-08-15 06:00:00.000000', '2025-08-24 02:00:00.000000', 1000, 12000.00, 'ACTIVO', '2025-08-01 03:09:03.765488', '2025-08-05 02:56:31.296191', 11, 6, 'eventos/bar111/guaracha_a_lo_que_marca_20250801_043636.png'),
(4, 'CantaLo-Loco', 'asdasdsd', '2025-10-01 03:51:00.000000', '2025-09-07 03:52:00.000000', 111, 14000.00, 'ACTIVO', '2025-08-01 03:52:20.146733', '2025-08-05 01:25:03.500206', 11, 16, 'eventos/bar111/cantalo-loco_20250801_043627.png'),
(5, 'Perro', 'asdsds', '2025-08-10 03:54:00.000000', '2025-08-17 03:56:00.000000', 200, 2000.00, 'ACTIVO', '2025-08-01 03:55:03.777143', '2025-08-05 01:23:56.580665', 11, 10, 'eventos/bar111/perro_20250801_043620.png'),
(6, 'disfraces', 'asdsadsd', '2025-08-31 03:57:00.000000', '2025-09-07 03:59:00.000000', 120, 13000.00, 'ACTIVO', '2025-08-01 03:57:28.510664', '2025-08-05 01:24:21.286924', 11, 14, 'eventos/bar111/disfraces_20250801_043606.png'),
(7, 'cantacanta', 'asdasd', '2025-10-12 04:24:00.000000', '2025-11-09 04:38:00.000000', 11, 1000.00, 'ACTIVO', '2025-08-01 04:24:32.822789', '2025-08-05 01:25:11.967112', 11, 16, 'eventos/bar111/cantacanta_20250801_043540.png'),
(8, 'oe', 'asdsdsd', '2025-08-01 04:47:00.000000', '2025-08-02 04:47:00.000000', 120, 35000.00, 'FINALIZADO', '2025-08-01 04:51:55.781356', '2025-08-01 04:51:55.781370', 11, 17, 'eventos/bar111/oe_20250801_045155.png'),
(9, 'oe kara', 'asdsd', '2025-08-01 04:52:00.000000', '2025-08-03 04:52:00.000000', 100, 30000.00, 'CANCELADO', '2025-08-01 04:52:20.459481', '2025-08-01 04:52:59.524138', 11, 16, 'eventos/bar111/oe_20250801_045220.png'),
(10, 'citas', 'adsds', '2025-08-17 04:53:00.000000', '2025-09-06 21:53:00.000000', 50, 50000.00, 'ACTIVO', '2025-08-01 04:58:18.322438', '2025-08-05 03:02:09.975523', 11, 18, 'eventos/bar111/citas_20250801_045818.png'),
(11, 'talentshowsss', 'adasds', '2025-08-05 02:01:00.000000', '2025-08-17 04:59:00.000000', 120, 32000.00, 'ACTIVO', '2025-08-01 04:58:54.862184', '2025-08-05 02:12:01.968276', 11, 12, 'eventos/bar111/talentshow_20250801_045854.png'),
(12, 'djcaca', 'nkjhfvytrdt', '2025-09-20 05:00:00.000000', '2025-10-11 05:00:00.000000', 300, 23000.00, 'ACTIVO', '2025-08-01 05:00:37.147505', '2025-08-05 01:26:04.441723', 11, 3, 'eventos/bar111/djcaca_20250801_050037.png'),
(13, 'retroi', 'kljbhgtydtrfy', '2025-08-14 05:01:00.000000', '2025-08-21 05:02:00.000000', 30, 444.00, 'ACTIVO', '2025-08-01 05:01:39.991507', '2025-08-05 02:56:12.061975', 11, 13, 'eventos/bar111/retroi_20250801_050139.png'),
(14, 'Dj seta', 'asdsd', '2025-08-03 17:00:00.000000', '2025-08-04 17:00:00.000000', 50, 15000.00, 'FINALIZADO', '2025-08-03 23:01:15.319881', '2025-08-03 23:01:15.319897', 15, 3, 'eventos/bar15/dj_seta_20250803_230115.jpeg'),
(15, 'Aleteo full party', 'asdasds', '2025-08-04 22:15:00.000000', '2025-08-10 22:17:00.000000', 120, 11000.00, 'ACTIVO', '2025-08-04 22:15:00.136441', '2025-08-05 02:11:48.164162', 11, 6, 'eventos/bar111/aleteo_full_party_20250804_221500.jpeg'),
(16, 'Dj Saoco', 'el mejor Dj del momento', '2025-08-10 17:00:00.000000', '2025-08-11 17:00:00.000000', 120, 13000.00, 'ACTIVO', '2025-08-05 01:20:43.640784', '2025-08-05 01:20:43.640797', 11, 3, 'eventos/bar111/dj_saoco_20250805_012043.jpg'),
(17, 'viejoteca', 'asdfasfdfsdf', '2025-08-17 17:00:00.000000', '2025-08-23 17:00:00.000000', 200, 11000.00, 'ACTIVO', '2025-08-05 02:57:39.161981', '2025-08-05 02:57:39.161992', 11, 13, 'eventos/bar111/viejoteca_20250805_025739.jpg'),
(18, 'Influencers meet', 'asdsdsd', '2025-08-15 17:00:00.000000', '2025-08-31 17:00:00.000000', 300, 60000.00, 'ACTIVO', '2025-08-05 02:58:33.405301', '2025-08-05 03:01:58.082478', 11, 7, 'eventos/bar111/influencers_meet_20250805_025833.jpg'),
(19, 'Hoy juega la sele', 'asdasdsad', '2025-08-09 17:00:00.000000', '2025-08-10 17:00:00.000000', 200, 2000.00, 'ACTIVO', '2025-08-09 23:07:00.065379', '2025-08-09 23:07:00.065394', 15, 20, 'eventos/bar15/hoy_juega_la_sele_20250809_230700.jpg'),
(20, 'Noche de Dj Plus', 'asdasdsadsD\r\nAS\r\nDAS\r\nDS\r\nAD\r\nAS\r\nD\r\nSD\r\n\r\ndsa', '2025-11-08 17:00:00.000000', '2025-11-09 17:00:00.000000', 200, 1.00, 'ACTIVO', '2025-08-18 16:08:22.836995', '2025-08-18 16:08:22.837006', 16, 3, 'eventos/mercado_pagobar/noche_de_dj_plus_20250818_160822.jpg'),
(21, 'Influ Pepito Gomez', 'asdasdasdsadasdasdasdasdasdasdsad\r\nASD\r\nASD\r\nAS\r\nDDsadadasdsadasds\r\nASD\r\nAS\r\nDSasds', '2025-10-11 17:00:00.000000', '2025-10-12 17:00:00.000000', 100, 1.00, 'ACTIVO', '2025-08-18 16:09:21.882071', '2025-08-18 16:09:21.882083', 16, 7, 'eventos/mercado_pagobar/influ_pepito_gomez_20250818_160921.jpg'),
(22, 'Noche de chicas', 'asdasdasdasdasdsa\r\nASD\r\nAS\r\nDAS\r\nDSA\r\n\r\nDSAdasdasdasdsa\r\nAS\r\nDASdasdsad\r\nASDasd', '2025-10-18 17:00:00.000000', '2025-10-19 17:00:00.000000', 100, 1.00, 'ACTIVO', '2025-08-18 16:10:04.943974', '2025-08-18 16:10:04.943984', 16, 17, 'eventos/mercado_pagobar/noche_de_chicas_20250818_161004.jpg'),
(23, 'Salsa timbal', 'asdasdasdasdasdgdfdfghfdgthetjtyh\r\nsdfhutyrhsbageRHJKU\r\nSDGHKYUDTJSRTBEARVT\r\nDFGHRJUYHTRGEfghrtttyujhrg\r\ngetrryjtehrgtghf', '2025-09-06 17:00:00.000000', '2025-09-07 17:00:00.000000', 150, 1.00, 'ACTIVO', '2025-08-18 16:10:49.143607', '2025-08-18 16:10:49.143623', 16, 11, 'eventos/mercado_pagobar/salsa_timbal_20250818_161049.jpg'),
(24, 'Old School Perreo', 'al;sshgbdkfrajewqftyu\r\nERtjkuuyrtjrhegwhtyjeykuryl\r\nERTjykurtjrhegwrhtwjmyk\r\nwrtjyyrheghytumkrtjhr', '2025-09-20 17:00:00.000000', '2025-09-21 17:00:00.000000', 300, 1.00, 'ACTIVO', '2025-08-18 16:11:31.329605', '2025-08-18 16:11:31.329621', 16, 10, 'eventos/mercado_pagobar/old_school_perreo_20250818_161131.jpg'),
(25, 'Citas Citas', 'asdfhgjkjthregwfghjhgf\r\nHFGHFGhfghfasdgdjfk\r\nFGHjgfhjdsf\r\nJytjhershjtyrhg', '2025-08-30 17:00:00.000000', '2025-08-31 17:00:00.000000', 50, 1.00, 'ACTIVO', '2025-08-18 16:12:23.429482', '2025-08-18 16:12:23.429492', 16, 18, 'eventos/mercado_pagobar/citas_citas_20250818_161223.jpg');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `payments_metodopago`
--

CREATE TABLE `payments_metodopago` (
  `id` bigint NOT NULL,
  `nombre` varchar(50) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `activo` tinyint(1) NOT NULL,
  `configuracion` json DEFAULT NULL,
  `es_online` tinyint(1) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `payments_metodopago`
--

INSERT INTO `payments_metodopago` (`id`, `nombre`, `activo`, `configuracion`, `es_online`) VALUES
(1, 'MERCADO_PAGO', 1, NULL, 1),
(2, 'EFECTIVO', 1, NULL, 0),
(3, 'PSE', 1, NULL, 1),
(4, 'TARJETA', 1, NULL, 1),
(5, 'EFECTIVO', 1, NULL, 0);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `payments_pago`
--

CREATE TABLE `payments_pago` (
  `id` bigint NOT NULL,
  `monto` decimal(12,2) NOT NULL,
  `fecha_creacion` datetime(6) NOT NULL,
  `fecha_actualizacion` datetime(6) NOT NULL,
  `metodo_pago_id` bigint NOT NULL,
  `reserva_id` bigint NOT NULL,
  `fecha_aprobacion` datetime(6) DEFAULT NULL,
  `metadata` json NOT NULL DEFAULT (_utf8mb3'{}'),
  `moneda` varchar(3) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `payment_id` varchar(255) COLLATE utf8mb4_spanish2_ci DEFAULT NULL,
  `preference_id` varchar(255) COLLATE utf8mb4_spanish2_ci DEFAULT NULL,
  `status` varchar(20) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `status_detail` varchar(50) COLLATE utf8mb4_spanish2_ci DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `payments_pago`
--

INSERT INTO `payments_pago` (`id`, `monto`, `fecha_creacion`, `fecha_actualizacion`, `metodo_pago_id`, `reserva_id`, `fecha_aprobacion`, `metadata`, `moneda`, `payment_id`, `preference_id`, `status`, `status_detail`) VALUES
(1, 3272000.00, '2025-08-18 00:32:37.997217', '2025-08-19 00:59:00.555219', 1, 127, NULL, '{}', 'COP', NULL, '2631604431-4dcd9680-cf4e-4690-87db-9255e246fb5e', 'rejected', 'Error en el proceso de pago.'),
(2, 3.00, '2025-08-18 16:30:11.843460', '2025-08-18 17:10:57.484473', 2, 135, NULL, '{}', 'COP', NULL, '2631604431-2d97735c-d6ff-4bc9-ad60-dd515c39dbe2', 'pending', 'Pendiente MP'),
(3, 3.00, '2025-08-18 16:43:47.037186', '2025-08-18 17:09:36.145136', 1, 131, NULL, '{}', 'COP', NULL, NULL, 'rejected', 'Error al crear preferencia: Error desconocido a...'),
(4, 505.00, '2025-08-18 17:51:45.869909', '2025-08-18 18:02:55.145681', 2, 137, NULL, '{}', 'COP', NULL, '2631604431-7065b2a2-ca04-4830-b995-d024ded4fd8e', 'approved', 'Pago aprobado'),
(5, 10001.00, '2025-08-18 18:16:02.043619', '2025-08-18 18:16:24.942997', 1, 133, NULL, '{}', 'COP', '122809775138', '2631604431-e9ea66b9-403d-4d1d-a29a-46b97ea4e28b', 'approved', 'Pago aprobado por Mercado Pago'),
(6, 506.00, '2025-08-19 01:03:01.996361', '2025-08-19 01:05:45.710882', 2, 140, NULL, '{}', 'COP', NULL, '2631604431-9ba88b52-4fe3-4d29-89d1-300128c3a682', 'rejected', 'Error en el proceso de pago.'),
(7, 752.00, '2025-08-19 01:30:15.081839', '2025-08-19 01:30:15.081853', 2, 144, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL),
(8, 652.00, '2025-08-19 01:37:28.300754', '2025-08-19 01:37:28.300769', 1, 148, NULL, '{}', 'COP', NULL, '2631604431-51b26f79-a2b5-4e83-804e-50435594c2ad', 'pending', 'Pendiente MP'),
(9, 602.00, '2025-08-19 01:39:40.720514', '2025-08-19 01:39:40.720529', 1, 149, NULL, '{}', 'COP', NULL, NULL, 'pending', 'Pendiente de pago'),
(12, 274000.00, '2025-08-19 01:56:13.455149', '2025-08-19 01:56:13.455162', 2, 156, NULL, '{}', 'COP', NULL, '2631604431-6af0c2e4-3ca4-4548-9169-877fdb55e0af', 'pending', 'Pendiente MP'),
(13, 102.00, '2025-08-25 20:39:25.123288', '2025-08-25 20:39:25.123298', 2, 158, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL),
(14, 1526000.00, '2025-08-25 20:43:05.083891', '2025-08-25 20:43:05.083902', 2, 160, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL),
(15, 1522000.00, '2025-08-25 20:43:58.212217', '2025-08-25 20:43:58.212228', 1, 161, NULL, '{}', 'COP', NULL, NULL, 'pending', 'Pendiente de pago'),
(16, 152.00, '2025-08-25 20:47:33.679284', '2025-08-25 20:47:33.679297', 2, 163, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL),
(17, 276000.00, '2025-08-25 20:48:17.040980', '2025-08-25 20:48:17.040992', 2, 165, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL),
(18, 102.00, '2025-08-25 20:50:48.360928', '2025-08-25 20:50:48.360940', 2, 167, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL),
(19, 1520000.00, '2025-08-25 20:54:05.559800', '2025-08-25 20:54:05.559812', 2, 169, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL),
(20, 202.00, '2025-08-25 20:57:36.539426', '2025-08-25 20:57:36.539438', 2, 171, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL),
(21, 1653000.00, '2025-08-25 21:01:42.429645', '2025-08-25 21:01:42.429659', 2, 172, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL),
(22, 3022000.00, '2025-08-25 21:02:16.560244', '2025-08-25 21:02:16.560257', 1, 173, NULL, '{}', 'COP', NULL, NULL, 'pending', 'Pendiente de pago'),
(23, 3276000.00, '2025-08-26 00:13:45.641315', '2025-08-26 00:13:45.641328', 2, 174, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL),
(24, 6026000.00, '2025-08-26 00:16:13.434655', '2025-08-26 00:16:13.434668', 2, 175, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL),
(25, 647000.00, '2025-08-26 01:06:49.241692', '2025-08-26 01:06:49.241704', 1, 176, NULL, '{}', 'COP', NULL, NULL, 'pending', 'Pendiente de pago'),
(26, 272000.00, '2025-08-26 01:07:07.905864', '2025-08-26 01:07:07.905879', 1, 177, NULL, '{}', 'COP', NULL, NULL, 'pending', 'Pendiente de pago'),
(27, 202.00, '2025-08-26 01:07:55.981708', '2025-08-26 01:07:55.981727', 2, 178, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL),
(28, 42.00, '2025-08-26 01:27:16.355019', '2025-08-26 01:27:16.355031', 2, 179, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL),
(29, 397000.00, '2025-08-26 01:28:26.913908', '2025-08-26 01:28:26.913924', 1, 180, NULL, '{}', 'COP', NULL, NULL, 'pending', 'Pendiente de pago'),
(30, 102.00, '2025-08-26 18:23:57.389345', '2025-08-26 18:23:57.389359', 2, 181, NULL, '{}', 'COP', NULL, '2631604431-ffedd279-4bc3-417f-b5ef-8355f07ba282', 'pending', 'Pendiente MP'),
(31, 1155.00, '2025-08-26 18:25:20.825885', '2025-08-26 19:40:28.661050', 1, 182, '2025-08-26 19:40:28.645908', '{}', 'COP', '123263800035', '2631604431-aa94c44b-9cea-481b-9921-af92a79cfb58', 'approved', 'accredited'),
(32, 502.00, '2025-08-26 18:32:26.796967', '2025-08-26 19:21:22.668917', 1, 183, NULL, '{}', 'COP', NULL, '2631604431-bbe03ef2-a7e5-407a-9f96-45089b01feaf', 'rejected', 'Error en el proceso de pago.'),
(33, 1070.00, '2025-08-26 19:30:37.953864', '2025-08-26 19:50:45.035810', 1, 184, '2025-08-26 19:50:45.020943', '{}', 'COP', '123803534124', '2631604431-0da35512-6aef-4af5-9d2b-5a59bc40fd71', 'approved', 'accredited'),
(34, 1056.00, '2025-08-26 19:34:09.318193', '2025-08-26 19:34:23.272498', 2, 185, '2025-08-26 19:34:23.261448', '{}', 'COP', '123264938609', '2631604431-65192913-df8a-47c4-945b-5b4614daa5bd', 'approved', 'accredited'),
(35, 120.00, '2025-08-26 21:29:15.973457', '2025-08-26 21:29:15.973471', 2, 186, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL),
(36, 106.00, '2025-08-26 21:30:13.365344', '2025-08-26 21:30:13.365359', 2, 187, NULL, '{}', 'COP', NULL, NULL, 'pending', NULL);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `reservations_reserva`
--

CREATE TABLE `reservations_reserva` (
  `id` bigint NOT NULL,
  `cantidad_sillas` int NOT NULL,
  `dia_reserva` datetime(6) NOT NULL,
  `estado` varchar(100) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `fecha_creacion` datetime(6) NOT NULL,
  `fecha_actualizacion` datetime(6) NOT NULL,
  `bar_id` bigint NOT NULL,
  `reservador_id` bigint NOT NULL,
  `tipo_reserva_id` bigint NOT NULL,
  `sugerencias` longtext COLLATE utf8mb4_spanish2_ci,
  `evento_id` bigint DEFAULT NULL,
  `monto_reserva` decimal(10,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `reservations_reserva`
--

INSERT INTO `reservations_reserva` (`id`, `cantidad_sillas`, `dia_reserva`, `estado`, `fecha_creacion`, `fecha_actualizacion`, `bar_id`, `reservador_id`, `tipo_reserva_id`, `sugerencias`, `evento_id`, `monto_reserva`) VALUES
(1, 2, '2025-08-16 04:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 01:01:07.724239', '2025-08-12 01:01:07.724245', 11, 6, 1, 'adfsdsd', NULL, 0.00),
(2, 2, '2025-08-16 04:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 01:01:07.724939', '2025-08-12 01:01:07.724946', 11, 6, 1, 'adfsdsd', NULL, 0.00),
(3, 3, '2025-08-16 03:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 01:02:16.311831', '2025-08-12 01:02:16.318082', 11, 6, 1, 'asdsd', NULL, 0.00),
(4, 3, '2025-08-16 03:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 01:02:16.312606', '2025-08-12 01:02:16.319318', 11, 6, 1, 'asdsd', NULL, 0.00),
(5, 2, '2025-08-16 03:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 01:03:40.813587', '2025-08-12 01:03:40.823512', 11, 6, 1, 'dfdfdd', NULL, 0.00),
(6, 2, '2025-08-16 03:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 01:03:40.814173', '2025-08-12 01:03:40.824093', 11, 6, 1, 'dfdfdd', NULL, 0.00),
(7, 2, '2025-08-16 03:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 01:06:27.220324', '2025-08-12 01:06:27.227363', 11, 6, 1, 'asdsd', NULL, 0.00),
(8, 2, '2025-08-16 03:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 01:06:27.220548', '2025-08-12 01:06:27.228369', 11, 6, 1, 'asdsd', NULL, 0.00),
(9, 4, '2025-08-16 02:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 01:12:40.860724', '2025-08-12 01:12:40.871724', 11, 6, 1, 'prueba', NULL, 0.00),
(10, 4, '2025-08-16 02:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 01:12:40.860942', '2025-08-12 01:12:40.872877', 11, 6, 1, 'prueba', NULL, 0.00),
(11, 6, '2025-08-17 02:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 01:32:08.013302', '2025-08-12 01:32:08.020460', 11, 6, 1, 'ja ja ja ja ja ', NULL, 0.00),
(12, 6, '2025-08-17 02:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 01:32:08.013535', '2025-08-12 01:32:08.021055', 11, 6, 1, 'ja ja ja ja ja ', NULL, 0.00),
(13, 3, '2025-08-24 03:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 02:35:11.899985', '2025-08-12 02:35:11.907246', 15, 6, 1, 'ultima', NULL, 0.00),
(14, 3, '2025-08-24 03:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 02:35:11.900216', '2025-08-12 02:35:11.907763', 15, 6, 1, 'ultima', NULL, 0.00),
(19, 4, '2025-08-31 04:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 02:56:47.620672', '2025-08-12 02:56:47.626907', 15, 6, 1, 'ttttt', NULL, 0.00),
(20, 4, '2025-08-31 04:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 02:56:47.620907', '2025-08-12 02:56:47.626353', 15, 6, 1, 'ttttt', NULL, 0.00),
(21, 2, '2025-08-24 04:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 02:57:32.116901', '2025-08-12 02:57:32.122202', 15, 6, 1, 'tytyty', NULL, 0.00),
(22, 2, '2025-08-24 04:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 02:57:32.117104', '2025-08-12 02:57:32.123534', 15, 6, 1, 'tytyty', NULL, 0.00),
(23, 2, '2025-08-23 17:05:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 03:01:31.325351', '2025-08-12 03:01:31.336108', 15, 6, 1, 'rererer', NULL, 0.00),
(24, 2, '2025-08-23 17:05:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 03:01:31.325594', '2025-08-12 03:01:31.336595', 15, 6, 1, 'rererer', NULL, 0.00),
(25, 4, '2025-08-15 17:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 22:51:52.730790', '2025-08-12 22:51:52.735578', 11, 6, 1, 'prue3ba evento', 18, 0.00),
(26, 4, '2025-08-15 17:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 22:51:52.731022', '2025-08-12 22:51:52.736380', 11, 6, 1, 'prue3ba evento', 18, 0.00),
(27, 5, '2025-08-10 03:54:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:00:47.196719', '2025-08-12 23:00:47.199436', 11, 6, 1, 'pp pp', 5, 0.00),
(28, 5, '2025-08-10 03:54:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:00:47.196970', '2025-08-12 23:00:47.200433', 11, 6, 1, 'pp pp', 5, 0.00),
(29, 2, '2025-08-14 05:01:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:05:28.963770', '2025-08-12 23:05:28.969498', 11, 6, 1, 'gghgh', 13, 0.00),
(30, 4, '2025-08-28 02:05:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:06:06.258969', '2025-08-12 23:06:06.263530', 11, 6, 1, 'dfdfdf', NULL, 0.00),
(32, 9, '2025-08-28 00:10:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:09:19.396593', '2025-08-12 23:09:19.401175', 11, 6, 1, 'trtrtr', NULL, 0.00),
(33, 9, '2025-08-17 04:53:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:11:49.610799', '2025-08-12 23:11:49.617367', 11, 6, 1, 'cvcvcv', 10, 0.00),
(34, 5, '2025-09-14 02:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:16:47.528563', '2025-08-12 23:16:47.535633', 11, 6, 1, 'rt 56', 1, 0.00),
(35, 4, '2025-08-17 02:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:21:33.119783', '2025-08-12 23:21:33.119789', 11, 6, 1, 'er er er ', 2, 0.00),
(36, 9, '2025-10-12 04:24:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:29:19.762163', '2025-08-12 23:29:19.764151', 11, 6, 1, '', 7, 0.00),
(37, 9, '2025-10-12 04:24:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:29:19.762998', '2025-08-12 23:29:19.765281', 11, 6, 1, '', 7, 0.00),
(38, 10, '2025-08-31 03:57:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:33:37.335563', '2025-08-12 23:33:37.338151', 11, 6, 1, 'eeeeeeeeeeeeeeeeee', 6, 0.00),
(39, 10, '2025-08-31 03:57:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:33:37.337342', '2025-08-12 23:33:37.339533', 11, 6, 1, 'eeeeeeeeeeeeeeeeee', 6, 0.00),
(44, 15, '2025-08-28 01:45:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:45:01.123934', '2025-08-12 23:45:01.130783', 11, 6, 1, '1515', NULL, 0.00),
(45, 15, '2025-08-28 01:45:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:45:01.124134', '2025-08-12 23:45:01.132167', 11, 6, 1, '1515', NULL, 0.00),
(46, 15, '2025-08-30 03:50:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:46:14.073657', '2025-08-12 23:46:14.079181', 11, 6, 1, 'nmnmnm', NULL, 0.00),
(47, 15, '2025-08-30 03:50:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-12 23:46:14.074293', '2025-08-12 23:46:14.080251', 11, 6, 1, 'nmnmnm', NULL, 0.00),
(54, 15, '2025-08-17 02:10:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-13 00:08:57.252153', '2025-08-13 00:08:57.257050', 11, 6, 1, 'tyt', NULL, 0.00),
(55, 15, '2025-08-17 02:10:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-13 00:08:57.252398', '2025-08-13 00:08:57.257991', 11, 6, 1, 'tyt', NULL, 0.00),
(60, 8, '2025-08-28 03:15:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-13 00:11:20.974799', '2025-08-13 00:11:20.979837', 11, 6, 1, 'tretre', NULL, 0.00),
(61, 8, '2025-08-28 03:15:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-13 00:11:20.975003', '2025-08-13 00:11:20.980992', 11, 6, 1, 'tretre', NULL, 0.00),
(63, 4, '2025-08-17 04:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-13 02:27:56.145760', '2025-08-13 02:27:56.155879', 11, 2, 1, 'sadsd', NULL, 0.00),
(65, 2, '2025-08-23 23:23:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 21:21:13.063518', '2025-08-15 21:21:13.069445', 11, 2, 1, 'asdsd', NULL, 0.00),
(66, 5, '2025-08-25 02:27:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 21:22:30.669406', '2025-08-15 21:22:30.681631', 11, 2, 1, 'dfgtgy', NULL, 0.00),
(67, 5, '2025-08-25 02:27:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 21:22:30.670027', '2025-08-15 21:22:30.682224', 11, 2, 1, 'dfgtgy', NULL, 0.00),
(69, 5, '2025-08-21 00:36:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 21:33:57.229629', '2025-08-15 21:33:57.229635', 11, 2, 1, 'bhnmnhm', NULL, 0.00),
(71, 2, '2025-08-30 00:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 21:57:08.908283', '2025-08-15 21:57:08.914895', 11, 2, 1, 'fvfgrf', NULL, 0.00),
(72, 2, '2025-08-27 02:05:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 22:02:04.753668', '2025-08-15 22:02:04.753675', 11, 2, 1, 'gfhgh', NULL, 0.00),
(73, 2, '2025-08-27 02:05:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 22:02:04.753924', '2025-08-15 22:02:04.753931', 11, 2, 1, 'gfhgh', NULL, 0.00),
(74, 2, '2025-08-29 02:07:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 22:04:01.281090', '2025-08-15 22:04:01.281097', 11, 2, 1, 'fdfdf', NULL, 0.00),
(75, 2, '2025-08-26 02:08:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 22:04:37.713667', '2025-08-15 22:04:37.713674', 11, 2, 1, 'klklklil', NULL, 0.00),
(76, 2, '2025-08-10 03:54:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 22:57:48.493330', '2025-08-15 22:57:48.493339', 11, 2, 1, 'Reserva para evento: Perro', NULL, 0.00),
(77, 2, '2025-09-20 05:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 22:58:36.416342', '2025-08-15 22:58:36.416349', 11, 2, 1, 'Reserva para evento: djcaca', NULL, 0.00),
(78, 2, '2025-10-12 04:24:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 22:59:45.068163', '2025-08-15 22:59:45.068171', 11, 2, 1, 'Reserva para evento: cantacanta', NULL, 0.00),
(79, 2, '2025-08-25 03:06:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 23:03:06.898671', '2025-08-15 23:03:06.898679', 11, 2, 1, 'hfjkjuk8uk', NULL, 0.00),
(80, 2, '2025-09-14 02:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 23:07:43.948995', '2025-08-15 23:07:43.949001', 11, 2, 1, 'ioioio', NULL, 0.00),
(81, 2, '2025-08-10 03:54:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 23:16:00.252680', '2025-08-15 23:16:00.252688', 11, 2, 1, 'asdsadsd', 5, 0.00),
(82, 2, '2025-08-10 03:54:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 23:33:52.259776', '2025-08-15 23:33:52.259782', 11, 2, 1, 'hgjhjh', 5, 0.00),
(83, 2, '2025-10-12 04:24:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 23:38:54.194117', '2025-08-15 23:38:54.194125', 11, 2, 1, 'asdkiyuoiuyikjhkj', 7, 0.00),
(84, 2, '2025-08-29 23:45:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 23:41:39.260315', '2025-08-15 23:41:39.260322', 11, 2, 1, 'yujko,ljk,kl', NULL, 0.00),
(85, 2, '2025-09-20 05:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-15 23:42:11.989473', '2025-08-15 23:42:11.989481', 11, 2, 1, 'sdfdfdfdf', 12, 0.00),
(86, 2, '2025-08-14 05:01:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 00:14:28.561196', '2025-08-16 00:14:28.561203', 11, 2, 1, 'SADQSSD', 13, 0.00),
(87, 2, '2025-08-15 17:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 00:15:10.676229', '2025-08-16 00:15:10.676235', 11, 2, 1, 'GHFDGFDG', 18, 0.00),
(88, 2, '2025-08-17 02:15:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 00:16:52.298011', '2025-08-16 00:16:52.298017', 11, 2, 1, 'asdsad', NULL, 0.00),
(89, 2, '2025-08-17 17:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 00:23:49.739261', '2025-08-16 00:23:49.739269', 11, 2, 1, 'rfgfdgfg', 17, 0.00),
(90, 2, '2025-08-10 03:54:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 00:24:43.923764', '2025-08-16 00:24:43.923771', 11, 2, 1, 'sdfdfdfd', 5, 0.00),
(91, 2, '2025-08-27 09:25:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 01:24:54.413271', '2025-08-16 01:24:54.413283', 11, 2, 1, 'sdsad', NULL, 0.00),
(92, 2, '2025-08-23 09:25:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 01:25:15.757508', '2025-08-16 01:25:15.757514', 11, 2, 1, 'dsadsdasdsad', NULL, 0.00),
(93, 2, '2025-08-22 17:40:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 01:37:09.820360', '2025-08-16 01:37:09.820368', 11, 2, 1, 'gchfdshgjhuiugyfjt', NULL, 0.00),
(94, 2, '2025-08-20 18:40:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 01:37:54.613525', '2025-08-16 01:37:54.613531', 11, 2, 1, 'ghfjdgrdfhj', NULL, 0.00),
(95, 2, '2025-08-23 17:45:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 01:46:33.162618', '2025-08-16 01:46:33.162624', 11, 2, 1, 'nmbvggsergdthfyh', NULL, 0.00),
(96, 2, '2025-08-22 17:45:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 01:47:43.369891', '2025-08-16 01:47:43.369900', 11, 2, 1, 'okpjihuyt65r7t7', NULL, 0.00),
(97, 2, '2025-08-26 04:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 01:58:01.038585', '2025-08-16 01:58:01.038591', 11, 2, 1, 'ertewdfer', NULL, 0.00),
(98, 2, '2025-08-27 17:15:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 02:12:41.609315', '2025-08-16 02:12:41.609321', 11, 2, 1, 'ertrgfdgf', NULL, 0.00),
(99, 2, '2025-08-05 02:01:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 02:13:34.543014', '2025-08-16 02:13:34.543023', 11, 2, 2, 'asdsd', 11, 0.00),
(100, 2, '2025-09-14 02:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 03:16:13.762650', '2025-08-16 03:16:13.762657', 11, 2, 2, 'asddsasad', 1, 0.00),
(101, 2, '2025-08-17 18:20:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 03:22:17.422537', '2025-08-16 03:22:17.422543', 11, 2, 1, 'fghdnfbsd', NULL, 0.00),
(102, 2, '2025-08-17 04:53:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 03:45:17.333846', '2025-08-16 03:45:17.333854', 11, 2, 2, 'edsdfsfdds', 10, 0.00),
(103, 2, '2025-08-17 02:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 03:46:33.210709', '2025-08-16 03:46:33.210715', 11, 2, 2, 'asdsdsad', 2, 0.00),
(104, 2, '2025-08-18 03:55:00.000000', 'ACTIVA', '2025-08-16 03:55:12.379055', '2025-08-16 03:55:12.379062', 11, 2, 2, 'asfasdsad', 3, 0.00),
(105, 2, '2025-08-15 06:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 03:55:12.382221', '2025-08-16 03:55:12.382228', 11, 2, 2, 'asfasdsad', 3, 0.00),
(106, 2, '2025-08-17 18:00:00.000000', 'ACTIVA', '2025-08-16 03:58:16.102837', '2025-08-16 03:58:16.102844', 11, 2, 2, 'asdsadsad', 13, 0.00),
(107, 2, '2025-08-14 05:01:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 03:58:16.105564', '2025-08-16 03:58:16.105570', 11, 2, 2, 'asdsadsad', 13, 0.00),
(108, 2, '2025-08-17 20:10:00.000000', 'ACTIVA', '2025-08-16 04:06:40.974572', '2025-08-16 04:06:40.974580', 11, 2, 2, 'asdasdsd', 7, 0.00),
(109, 2, '2025-10-12 04:24:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 04:06:40.977620', '2025-08-16 04:06:40.977626', 11, 2, 2, 'asdasdsd', 7, 0.00),
(110, 2, '2025-08-17 19:10:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 04:08:41.365693', '2025-08-16 04:08:41.365701', 11, 2, 2, 'asdasdsad', 7, 0.00),
(111, 2, '2025-10-12 04:24:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 04:08:41.368934', '2025-08-16 04:08:41.368942', 11, 2, 2, 'asdasdsad', 7, 0.00),
(112, 2, '2025-08-17 19:12:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 04:10:25.232301', '2025-08-16 04:10:25.232308', 11, 2, 2, 'adsadsasdsd', 12, 0.00),
(113, 2, '2025-09-20 05:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 04:10:25.235312', '2025-08-16 04:10:25.235319', 11, 2, 2, 'adsadsasdsd', 12, 0.00),
(114, 2, '2025-08-17 18:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 04:25:35.846052', '2025-08-16 04:25:35.846059', 11, 2, 3, 'cvb cvbvcb', NULL, 0.00),
(115, 2, '2025-08-16 19:40:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 04:37:59.110512', '2025-08-16 04:37:59.110519', 11, 2, 3, 'x cvccvcvc', NULL, 0.00),
(116, 2, '2025-08-17 19:55:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 04:54:06.561641', '2025-08-16 04:54:06.561648', 11, 2, 3, 'sdzfdadsdsd', NULL, 0.00),
(117, 2, '2025-08-17 19:55:00.000000', 'CANCELADA', '2025-08-16 04:55:04.312351', '2025-08-17 17:46:14.166430', 11, 2, 3, 'fdfdfdf', NULL, 0.00),
(118, 2, '2025-08-16 21:05:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 05:00:49.120019', '2025-08-16 05:00:49.120025', 11, 2, 1, 'asdsads', NULL, 0.00),
(119, 2, '2025-08-16 07:12:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 05:11:36.787026', '2025-08-16 05:11:36.787033', 11, 2, 2, 'asdsdsd', 5, 0.00),
(120, 2, '2025-08-16 07:12:00.000000', 'CANCELADA', '2025-08-16 05:11:36.789286', '2025-08-17 18:12:22.226175', 11, 2, 2, 'asdsdsd', 5, 0.00),
(121, 2, '2025-08-17 08:17:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 05:13:01.517559', '2025-08-16 05:13:01.517566', 11, 2, 2, 'zxczxcxzc', 12, 0.00),
(122, 2, '2025-08-17 08:17:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-16 05:13:01.519770', '2025-08-16 05:13:01.519776', 11, 2, 2, 'zxczxcxzc', 12, 0.00),
(123, 4, '2025-08-31 02:20:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-17 18:19:25.274033', '2025-08-17 18:19:25.274039', 15, 2, 1, 'asdsadsd', NULL, 0.00),
(124, 2, '2025-08-29 21:35:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-17 18:33:17.593231', '2025-08-17 18:33:17.593237', 11, 2, 1, 'dfgfg', NULL, 0.00),
(126, 2, '2025-09-05 00:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-17 20:30:19.422346', '2025-08-17 20:30:19.422353', 11, 2, 2, '4/9/2025 4:40 pm', 18, 0.00),
(127, 2, '2025-09-05 00:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-17 20:30:19.425663', '2025-08-19 00:59:00.551758', 11, 2, 2, '4/9/2025 4:40 pm', 18, 0.00),
(130, 2, '2025-08-21 08:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-18 16:26:08.746055', '2025-08-18 16:26:08.746063', 16, 7, 2, 'test', 21, 0.00),
(131, 2, '2025-08-21 08:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-18 16:26:08.750163', '2025-08-18 16:26:08.750168', 16, 7, 2, 'test', 21, 0.00),
(132, 2, '2025-08-24 02:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-18 16:28:00.872372', '2025-08-18 16:28:00.872378', 16, 7, 2, 'test', 21, 0.00),
(133, 2, '2025-08-24 02:30:00.000000', 'ACTIVA', '2025-08-18 16:28:00.876536', '2025-08-18 18:16:24.939334', 16, 7, 2, 'test', 21, 3.00),
(134, 2, '2025-08-24 01:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-18 16:30:11.833961', '2025-08-18 16:30:11.833967', 16, 7, 2, 'test', 21, 0.00),
(135, 2, '2025-08-24 01:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-18 16:30:11.838154', '2025-08-18 16:30:11.838160', 16, 7, 2, 'test', 21, 0.00),
(136, 5, '2025-08-24 02:55:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-18 17:51:45.845017', '2025-08-18 17:51:45.845024', 16, 7, 2, 'test', 24, 0.00),
(137, 5, '2025-08-24 02:55:00.000000', 'ACTIVA', '2025-08-18 17:51:45.856278', '2025-08-18 18:02:55.138403', 16, 7, 2, 'test', 24, 505.00),
(138, 6, '2025-10-13 01:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-19 01:01:38.560803', '2025-08-19 01:01:38.560809', 16, 7, 1, 'test  esteban prueba mirando', NULL, 0.00),
(139, 6, '2025-10-20 01:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-19 01:03:01.978188', '2025-08-19 01:03:01.978193', 16, 7, 2, 'test prueba esteban mirando', 22, 0.00),
(140, 6, '2025-10-20 01:00:00.000000', 'CANCELADA', '2025-08-19 01:03:01.987015', '2025-08-26 00:29:36.200143', 16, 7, 2, 'test prueba esteban mirando', 22, 0.00),
(141, 2, '2025-08-30 04:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-19 01:27:21.338620', '2025-08-19 01:27:21.338627', 16, 7, 1, 'asdfhdgssdfgsdA', NULL, 0.00),
(142, 2, '2025-08-28 03:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-19 01:28:55.538788', '2025-08-19 01:28:55.538795', 16, 7, 1, 'asdasdasd', NULL, 0.00),
(143, 2, '2025-08-31 04:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-19 01:30:15.070105', '2025-08-19 01:30:15.070111', 16, 7, 2, 'zxczxnbvcx', 25, 0.00),
(144, 2, '2025-08-31 04:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-19 01:30:15.075034', '2025-08-19 01:30:15.075039', 16, 7, 2, 'zxczxnbvcx', 25, 0.00),
(145, 2, '2025-08-30 19:38:00.000000', 'CANCELADA', '2025-08-19 01:32:32.386341', '2025-08-25 22:34:24.465405', 16, 7, 1, 'zdvbxncvjghmcnfxbdvsca', NULL, 0.00),
(146, 2, '2025-08-31 04:40:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-19 01:35:12.245836', '2025-08-19 01:35:12.245843', 16, 7, 1, 'r6yuikDFSSGFDFG', NULL, 0.00),
(147, 2, '2025-08-31 03:38:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-19 01:36:17.578365', '2025-08-19 01:36:17.578372', 16, 7, 1, ' xbsfgbhdfh', NULL, 0.00),
(148, 2, '2025-08-30 17:40:00.000000', 'CANCELADA', '2025-08-19 01:37:28.286591', '2025-08-26 00:29:54.995647', 16, 7, 1, 'j,lhmjghnfgbdfsdfghd', NULL, 0.00),
(149, 2, '2025-08-29 04:40:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-19 01:39:40.707001', '2025-08-19 01:39:40.707007', 16, 7, 1, 'dfgjhsgesdhfgd', NULL, 0.00),
(150, 2, '2025-08-27 17:40:00.000000', 'POR PAGAR', '2025-08-19 01:40:08.688816', '2025-08-25 23:28:58.475459', 16, 7, 2, 'hdjfghsfgfAWSFSDSG', 23, 0.00),
(151, 2, '2025-08-27 17:40:00.000000', 'POR PAGAR', '2025-08-19 01:40:08.699089', '2025-08-25 23:56:38.102498', 16, 7, 2, 'hdjfghsfgfAWSFSDSG', 23, 0.00),
(152, 2, '2025-08-30 17:44:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-19 01:41:19.084623', '2025-08-19 01:41:19.084629', 16, 7, 2, 'ASDASDSADSD', 23, 0.00),
(155, 2, '2025-09-06 17:00:00.000000', 'POR PAGAR', '2025-08-19 01:56:13.439909', '2025-08-25 23:23:15.590058', 11, 7, 2, 'htdgfdrg', 3, 0.00),
(156, 2, '2025-09-06 17:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-19 01:56:13.448865', '2025-08-19 01:56:13.448871', 11, 7, 2, 'htdgfdrg', 3, 0.00),
(157, 2, '2025-08-31 02:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-25 20:39:25.110496', '2025-08-25 20:39:25.110502', 16, 2, 2, 'yurtnehbrgtvewedqertghj', 21, 0.00),
(158, 2, '2025-08-31 02:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-25 20:39:25.115875', '2025-08-25 20:39:25.115880', 16, 2, 2, 'yurtnehbrgtvewedqertghj', 21, 0.00),
(159, 2, '2025-08-31 02:50:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-25 20:43:05.073074', '2025-08-25 20:43:05.073080', 11, 2, 2, 'uymnrbgefvefdwrfgbh', 6, 0.00),
(160, 2, '2025-08-31 02:50:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-25 20:43:05.078918', '2025-08-25 20:43:05.078925', 11, 2, 2, 'uymnrbgefvefdwrfgbh', 6, 0.00),
(161, 2, '2025-08-31 02:50:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-25 20:43:58.205099', '2025-08-25 20:43:58.205105', 11, 2, 1, 'uyrjtnehrbwgtevqrwty', NULL, 0.00),
(162, 2, '2025-08-31 02:50:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-25 20:47:33.666029', '2025-08-25 20:47:33.666035', 16, 2, 2, 'uk,tyjrthertwerfwty', 21, 0.00),
(163, 2, '2025-08-31 02:50:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-25 20:47:33.672275', '2025-08-25 20:47:33.672280', 16, 2, 2, 'uk,tyjrthertwerfwty', 21, 0.00),
(164, 2, '2025-09-07 02:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-25 20:48:17.027138', '2025-08-25 20:48:17.027144', 11, 2, 2, 'yjhtegrefwq', 6, 0.00),
(165, 2, '2025-09-07 02:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-25 20:48:17.035578', '2025-08-25 20:48:17.035584', 11, 2, 2, 'yjhtegrefwq', 6, 0.00),
(166, 2, '2025-08-31 01:55:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-25 20:50:48.352163', '2025-08-25 20:50:48.352169', 16, 2, 2, 'ujkl,tyhjtghrfgbefrwedqwrt', 23, 0.00),
(167, 2, '2025-08-31 01:55:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-25 20:50:48.356229', '2025-08-25 20:50:48.356234', 16, 2, 2, 'ujkl,tyhjtghrfgbefrwedqwrt', 23, 0.00),
(168, 2, '2025-08-31 02:00:00.000000', 'CANCELADA', '2025-08-25 20:54:05.550694', '2025-08-25 22:00:28.549035', 11, 2, 2, '8iu57ytnrewrty', 1, 0.00),
(169, 2, '2025-08-31 02:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-25 20:54:05.554780', '2025-08-25 20:54:05.554785', 11, 2, 2, '8iu57ytnrewrty', 1, 0.00),
(170, 2, '2025-08-31 01:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-25 20:57:36.530013', '2025-08-25 20:57:36.530019', 16, 2, 2, 'asdfashrtewadsfad', 24, 0.00),
(171, 2, '2025-08-31 01:00:00.000000', 'CANCELADA', '2025-08-25 20:57:36.534036', '2025-08-25 22:00:12.599211', 16, 2, 2, 'asdfashrtewadsfad', 24, 0.00),
(172, 2, '2025-08-31 03:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-25 21:01:42.422090', '2025-08-25 21:01:42.422096', 11, 2, 2, 'sdthjt564yurtkiyrujtrvf', 4, 0.00),
(173, 2, '2025-08-31 03:00:00.000000', 'CANCELADA', '2025-08-25 21:02:16.554279', '2025-08-25 21:17:34.605812', 11, 2, 1, 'adsfhgjtyru53452y5', NULL, 0.00),
(174, 2, '2025-08-27 00:13:00.000000', 'CANCELADA', '2025-08-26 00:13:45.633917', '2025-08-26 00:51:18.630691', 11, 7, 2, 'b cvxzsDAddFGHH', 6, 0.00),
(175, 2, '2025-08-27 00:16:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-26 00:16:13.429022', '2025-08-26 00:16:13.429028', 11, 7, 2, 'Reserva para evento: disfraces', 6, 0.00),
(176, 2, '2025-08-31 02:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-26 01:06:49.235544', '2025-08-26 01:06:49.235550', 11, 7, 1, 'wq52353454rfdf', NULL, 0.00),
(177, 2, '2025-09-03 18:10:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-26 01:07:07.893869', '2025-08-26 01:07:07.893876', 11, 7, 1, 'dgfgedrfgdfgf', NULL, 0.00),
(178, 2, '2025-09-06 02:07:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-26 01:07:55.970481', '2025-08-26 01:07:55.970488', 16, 7, 2, 'fdgdfgfg', 25, 0.00),
(179, 2, '2025-09-20 17:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-26 01:27:16.349632', '2025-08-26 01:27:16.349637', 16, 7, 2, 'SDAFFGGHS', 24, 0.00),
(180, 2, '2025-09-05 18:30:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-26 01:28:26.907392', '2025-08-26 01:28:26.907398', 11, 7, 1, '', NULL, 0.00),
(181, 2, '2025-09-20 17:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-26 18:23:57.383040', '2025-08-26 18:23:57.383047', 16, 7, 2, 'fsdadsadds', 24, 102.00),
(182, 5, '2025-09-06 22:30:00.000000', 'ACTIVA', '2025-08-26 18:25:20.814555', '2025-08-26 19:40:28.646678', 16, 7, 1, 'asdfsdgdsffgsdfdf', NULL, 1155.00),
(183, 2, '2025-09-06 22:30:00.000000', 'ACTIVA', '2025-08-26 18:32:26.787698', '2025-08-26 19:21:22.664243', 16, 7, 1, 'wertryjhrgefw', NULL, 502.00),
(184, 10, '2025-09-06 22:30:00.000000', 'ACTIVA', '2025-08-26 19:30:37.940817', '2025-08-26 19:50:45.021564', 16, 7, 1, 'AADFJHBSGAfsgdhh', NULL, 1070.00),
(185, 6, '2025-10-18 17:00:00.000000', 'ACTIVA', '2025-08-26 19:34:09.302601', '2025-08-26 19:34:23.261989', 16, 7, 2, 'ASDGFGFDGFG', 22, 1056.00),
(186, 20, '2025-09-06 17:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-26 21:29:15.966516', '2025-08-26 21:29:15.966523', 16, 7, 2, 'Reserva para evento: Salsa timbal', 23, 120.00),
(187, 6, '2025-08-30 17:00:00.000000', 'PENDIENTE_POR_PAGO', '2025-08-26 21:30:13.355464', '2025-08-26 21:30:13.355471', 16, 7, 2, 'Reserva para evento: Citas Citas', 25, 106.00);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `reservations_reservabebida`
--

CREATE TABLE `reservations_reservabebida` (
  `id` bigint NOT NULL,
  `cantidad` int UNSIGNED NOT NULL,
  `precio_unitario` decimal(10,2) NOT NULL,
  `subtotal` decimal(10,2) NOT NULL,
  `bebida_id` bigint NOT NULL,
  `reserva_id` bigint NOT NULL
) ;

--
-- Volcado de datos para la tabla `reservations_reservabebida`
--

INSERT INTO `reservations_reservabebida` (`id`, `cantidad`, `precio_unitario`, `subtotal`, `bebida_id`, `reserva_id`) VALUES
(1, 1, 125000.00, 125000.00, 7, 1),
(2, 1, 125000.00, 125000.00, 7, 2),
(3, 1, 125000.00, 125000.00, 7, 3),
(4, 1, 125000.00, 125000.00, 7, 4),
(5, 1, 125000.00, 125000.00, 7, 5),
(6, 1, 125000.00, 125000.00, 7, 6),
(7, 1, 125000.00, 125000.00, 7, 7),
(8, 1, 125000.00, 125000.00, 7, 8),
(9, 2, 125000.00, 250000.00, 7, 9),
(10, 2, 125000.00, 250000.00, 7, 10),
(11, 4, 125000.00, 500000.00, 7, 11),
(12, 4, 125000.00, 500000.00, 7, 12),
(13, 1, 370000.00, 370000.00, 12, 13),
(14, 1, 370000.00, 370000.00, 12, 14),
(15, 1, 370000.00, 370000.00, 12, 19),
(16, 1, 370000.00, 370000.00, 12, 20),
(17, 1, 125000.00, 125000.00, 4, 21),
(18, 1, 125000.00, 125000.00, 4, 22),
(19, 1, 138000.00, 138000.00, 2, 23),
(20, 2, 170000.00, 340000.00, 9, 23),
(21, 1, 125000.00, 125000.00, 4, 23),
(22, 1, 370000.00, 370000.00, 12, 23),
(23, 1, 138000.00, 138000.00, 2, 24),
(24, 2, 170000.00, 340000.00, 9, 24),
(25, 1, 125000.00, 125000.00, 4, 24),
(26, 1, 370000.00, 370000.00, 12, 24),
(27, 3, 125000.00, 375000.00, 7, 30),
(28, 2, 125000.00, 250000.00, 7, 32),
(29, 6, 125000.00, 750000.00, 7, 35),
(30, 3, 125000.00, 375000.00, 7, 44),
(31, 3, 125000.00, 375000.00, 7, 45),
(32, 1, 1500000.00, 1500000.00, 8, 46),
(33, 2, 125000.00, 250000.00, 7, 46),
(34, 1, 1500000.00, 1500000.00, 8, 47),
(35, 2, 125000.00, 250000.00, 7, 47),
(36, 3, 125000.00, 375000.00, 7, 54),
(37, 3, 125000.00, 375000.00, 7, 55),
(38, 2, 125000.00, 250000.00, 7, 60),
(39, 2, 125000.00, 250000.00, 7, 61),
(42, 1, 1500000.00, 1500000.00, 8, 63),
(43, 2, 125000.00, 250000.00, 7, 63),
(44, 1, 1500000.00, 1500000.00, 8, 65),
(45, 3, 125000.00, 375000.00, 7, 65),
(48, 2, 1500000.00, 3000000.00, 8, 66),
(49, 4, 125000.00, 500000.00, 7, 66),
(50, 2, 1500000.00, 3000000.00, 8, 67),
(51, 4, 125000.00, 500000.00, 7, 67),
(54, 3, 1500000.00, 4500000.00, 8, 69),
(55, 3, 125000.00, 375000.00, 7, 69),
(58, 1, 1500000.00, 1500000.00, 8, 71),
(59, 1, 125000.00, 125000.00, 7, 71),
(60, 2, 1500000.00, 3000000.00, 8, 72),
(61, 2, 125000.00, 250000.00, 7, 72),
(62, 2, 1500000.00, 3000000.00, 8, 73),
(63, 2, 125000.00, 250000.00, 7, 73),
(64, 3, 1500000.00, 4500000.00, 8, 74),
(65, 3, 125000.00, 375000.00, 7, 74),
(66, 4, 1500000.00, 6000000.00, 8, 75),
(67, 4, 125000.00, 500000.00, 7, 75),
(68, 2, 1500000.00, 3000000.00, 8, 79),
(69, 2, 125000.00, 250000.00, 7, 79),
(70, 3, 1500000.00, 4500000.00, 8, 80),
(71, 3, 125000.00, 375000.00, 7, 80),
(72, 2, 125000.00, 250000.00, 7, 81),
(73, 3, 1500000.00, 4500000.00, 8, 82),
(74, 3, 125000.00, 375000.00, 7, 82),
(75, 4, 1500000.00, 6000000.00, 8, 83),
(76, 4, 125000.00, 500000.00, 7, 83),
(77, 2, 1500000.00, 3000000.00, 8, 84),
(78, 2, 125000.00, 250000.00, 7, 84),
(79, 3, 1500000.00, 4500000.00, 8, 85),
(80, 3, 125000.00, 375000.00, 7, 85),
(81, 2, 1500000.00, 3000000.00, 8, 86),
(82, 2, 125000.00, 250000.00, 7, 86),
(83, 2, 125000.00, 250000.00, 7, 87),
(84, 3, 1500000.00, 4500000.00, 8, 88),
(85, 2, 125000.00, 250000.00, 7, 88),
(86, 2, 1500000.00, 3000000.00, 8, 89),
(87, 2, 125000.00, 250000.00, 7, 89),
(88, 2, 1500000.00, 3000000.00, 8, 90),
(89, 2, 125000.00, 250000.00, 7, 90),
(90, 2, 1500000.00, 3000000.00, 8, 91),
(91, 2, 125000.00, 250000.00, 7, 92),
(92, 2, 1500000.00, 3000000.00, 8, 93),
(93, 2, 1500000.00, 3000000.00, 8, 94),
(94, 2, 125000.00, 250000.00, 7, 95),
(95, 3, 1500000.00, 4500000.00, 8, 96),
(96, 2, 1500000.00, 3000000.00, 8, 97),
(97, 2, 125000.00, 250000.00, 7, 98),
(98, 2, 1500000.00, 3000000.00, 8, 99),
(99, 3, 1500000.00, 4500000.00, 8, 100),
(100, 1, 1500000.00, 1500000.00, 8, 101),
(101, 1, 125000.00, 125000.00, 7, 101),
(102, 2, 1500000.00, 3000000.00, 8, 102),
(103, 2, 125000.00, 250000.00, 7, 102),
(104, 2, 1500000.00, 3000000.00, 8, 103),
(105, 2, 1500000.00, 3000000.00, 8, 105),
(106, 1, 1500000.00, 1500000.00, 8, 107),
(107, 2, 1500000.00, 3000000.00, 8, 109),
(108, 3, 1500000.00, 4500000.00, 8, 111),
(109, 2, 1500000.00, 3000000.00, 8, 113),
(110, 1, 1500000.00, 1500000.00, 8, 118),
(111, 1, 138000.00, 138000.00, 2, 123),
(112, 1, 1500000.00, 1500000.00, 8, 124),
(115, 2, 1500000.00, 3000000.00, 8, 127),
(116, 2, 125000.00, 250000.00, 7, 127),
(118, 1, 1.00, 1.00, 17, 131),
(119, 1, 1.00, 1.00, 19, 133),
(121, 1, 50.00, 50.00, 13, 137),
(122, 1, 50.00, 50.00, 14, 137),
(123, 1, 100.00, 100.00, 15, 137),
(124, 2, 50.00, 100.00, 18, 137),
(125, 2, 50.00, 100.00, 21, 137),
(126, 1, 100.00, 100.00, 20, 137),
(127, 2, 30.00, 60.00, 17, 138),
(128, 1, 50.00, 50.00, 21, 138),
(129, 4, 100.00, 400.00, 20, 138),
(130, 2, 50.00, 100.00, 18, 140),
(131, 2, 50.00, 100.00, 21, 140),
(132, 3, 100.00, 300.00, 20, 140),
(133, 2, 50.00, 100.00, 13, 141),
(134, 3, 30.00, 90.00, 17, 141),
(135, 4, 100.00, 400.00, 19, 141),
(136, 6, 100.00, 600.00, 20, 142),
(137, 3, 50.00, 150.00, 13, 144),
(138, 6, 100.00, 600.00, 20, 144),
(139, 6, 100.00, 600.00, 20, 145),
(140, 3, 50.00, 150.00, 14, 146),
(141, 4, 100.00, 400.00, 19, 146),
(142, 4, 50.00, 200.00, 14, 147),
(143, 5, 30.00, 150.00, 17, 147),
(144, 5, 50.00, 250.00, 18, 147),
(148, 3, 50.00, 150.00, 13, 149),
(149, 3, 100.00, 300.00, 15, 149),
(150, 3, 20.00, 60.00, 16, 149),
(151, 3, 30.00, 90.00, 17, 149),
(152, 3, 50.00, 150.00, 18, 151),
(153, 3, 50.00, 150.00, 21, 151),
(154, 3, 100.00, 300.00, 20, 151),
(160, 2, 125000.00, 250000.00, 7, 156),
(161, 1, 50.00, 50.00, 13, 158),
(162, 1, 50.00, 50.00, 14, 158),
(163, 1, 1500000.00, 1500000.00, 8, 160),
(164, 1, 1500000.00, 1500000.00, 8, 161),
(165, 1, 50.00, 50.00, 14, 163),
(166, 1, 100.00, 100.00, 15, 163),
(167, 2, 125000.00, 250000.00, 7, 165),
(168, 2, 50.00, 100.00, 13, 167),
(169, 1, 1500000.00, 1500000.00, 8, 169),
(170, 2, 100.00, 200.00, 15, 171),
(171, 1, 1500000.00, 1500000.00, 8, 172),
(172, 1, 125000.00, 125000.00, 7, 172),
(173, 2, 1500000.00, 3000000.00, 8, 173),
(177, 5, 125000.00, 625000.00, 7, 176),
(178, 2, 125000.00, 250000.00, 7, 177),
(179, 2, 100.00, 200.00, 15, 178),
(180, 2, 20.00, 40.00, 16, 179),
(181, 3, 125000.00, 375000.00, 7, 180),
(182, 2, 50.00, 100.00, 13, 181),
(183, 3, 50.00, 150.00, 14, 182),
(184, 4, 100.00, 400.00, 19, 182),
(185, 3, 50.00, 150.00, 18, 182),
(186, 3, 50.00, 150.00, 21, 182),
(187, 3, 100.00, 300.00, 20, 182),
(188, 5, 100.00, 500.00, 20, 183),
(189, 1, 50.00, 50.00, 13, 184),
(190, 2, 30.00, 60.00, 17, 184),
(191, 3, 100.00, 300.00, 19, 184),
(192, 3, 50.00, 150.00, 18, 184),
(193, 4, 50.00, 200.00, 21, 184),
(194, 3, 100.00, 300.00, 20, 184),
(195, 2, 50.00, 100.00, 13, 185),
(196, 4, 50.00, 200.00, 14, 185),
(197, 4, 100.00, 400.00, 15, 185),
(198, 1, 50.00, 50.00, 18, 185),
(199, 2, 50.00, 100.00, 21, 185),
(200, 2, 100.00, 200.00, 20, 185),
(201, 1, 100.00, 100.00, 20, 186),
(202, 5, 20.00, 100.00, 16, 187);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `reservations_tiporeserva`
--

CREATE TABLE `reservations_tiporeserva` (
  `id` bigint NOT NULL,
  `nombre` varchar(100) COLLATE utf8mb4_spanish2_ci NOT NULL,
  `descripcion` longtext COLLATE utf8mb4_spanish2_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish2_ci;

--
-- Volcado de datos para la tabla `reservations_tiporeserva`
--

INSERT INTO `reservations_tiporeserva` (`id`, `nombre`, `descripcion`) VALUES
(1, 'Reserva en grupo', 'Opción para asistir con amigos o conocidos. Permite formar grupos de hasta 20 personas o más, ideal para celebraciones o salidas colectivas.'),
(2, 'Evento reserva', 'Opción para asistir con amigos o conocidos a un evento creado por un bar. Permite formar grupos de hasta 20 personas o más, ideal para celebraciones o salidas colectivas.'),
(3, 'RESERVA BAR', 'Reserva para bar');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `accounts_reservador`
--
ALTER TABLE `accounts_reservador`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `usuario_id` (`usuario_id`);

--
-- Indices de la tabla `accounts_tipousuario`
--
ALTER TABLE `accounts_tipousuario`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `accounts_usuario`
--
ALTER TABLE `accounts_usuario`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `email` (`email`),
  ADD KEY `accounts_usuario_tipo_usuario_id_96c0317a_fk_accounts_` (`tipo_usuario_id`);

--
-- Indices de la tabla `accounts_usuario_groups`
--
ALTER TABLE `accounts_usuario_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `accounts_usuario_groups_usuario_id_group_id_90f476d3_uniq` (`usuario_id`,`group_id`),
  ADD KEY `accounts_usuario_groups_group_id_81d91a41_fk_auth_group_id` (`group_id`);

--
-- Indices de la tabla `accounts_usuario_user_permissions`
--
ALTER TABLE `accounts_usuario_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `accounts_usuario_user_pe_usuario_id_permission_id_0065a2ce_uniq` (`usuario_id`,`permission_id`),
  ADD KEY `accounts_usuario_use_permission_id_3de42c14_fk_auth_perm` (`permission_id`);

--
-- Indices de la tabla `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indices de la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indices de la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indices de la tabla `bars_gestorbar`
--
ALTER TABLE `bars_gestorbar`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `usuario_id` (`usuario_id`),
  ADD UNIQUE KEY `bars_gestorbar_NIT_732f3c9d_uniq` (`NIT`),
  ADD KEY `bars_gestorbar_tipo_musica_id_4f078e2a_fk_bars_tipomusica_id` (`tipo_musica_id`),
  ADD KEY `bars_gestorbar_nombre_bar_5f35206a` (`nombre_bar`);

--
-- Indices de la tabla `bars_localidad`
--
ALTER TABLE `bars_localidad`
  ADD PRIMARY KEY (`id`),
  ADD KEY `bars_localidad_localidad_804edc74` (`localidad`);

--
-- Indices de la tabla `bars_tipomusica`
--
ALTER TABLE `bars_tipomusica`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `bars_ubicacion`
--
ALTER TABLE `bars_ubicacion`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `bar_id` (`bar_id`),
  ADD KEY `bars_ubicacion_localidad_id_b604709c_fk_bars_localidad_id` (`localidad_id`);

--
-- Indices de la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_accounts_usuario_id` (`user_id`);

--
-- Indices de la tabla `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indices de la tabla `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Indices de la tabla `drinks_bebidabar`
--
ALTER TABLE `drinks_bebidabar`
  ADD PRIMARY KEY (`id`),
  ADD KEY `drinks_bebidabar_bar_id_67f842c7_fk_bars_gestorbar_id` (`bar_id`),
  ADD KEY `drinks_bebidabar_marca_id_47573e54_fk_drinks_marca_id` (`marca_id`),
  ADD KEY `drinks_bebidabar_precio_961a06c6` (`precio`);

--
-- Indices de la tabla `drinks_marca`
--
ALTER TABLE `drinks_marca`
  ADD PRIMARY KEY (`id`),
  ADD KEY `drinks_marca_tipo_bebida_id_4d3dec28_fk_drinks_tipobebida_id` (`tipo_bebida_id`),
  ADD KEY `drinks_marca_activo_b5366b98` (`activo`);

--
-- Indices de la tabla `drinks_tipobebida`
--
ALTER TABLE `drinks_tipobebida`
  ADD PRIMARY KEY (`id`),
  ADD KEY `drinks_tipobebida_nombre_e918635a` (`nombre`);

--
-- Indices de la tabla `events_categoriaevento`
--
ALTER TABLE `events_categoriaevento`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `events_evento`
--
ALTER TABLE `events_evento`
  ADD PRIMARY KEY (`id`),
  ADD KEY `events_evento_bar_id_f8653ed0_fk_bars_gestorbar_id` (`bar_id`),
  ADD KEY `events_evento_categoria_id_c0fdd161_fk_events_categoriaevento_id` (`categoria_id`);

--
-- Indices de la tabla `payments_metodopago`
--
ALTER TABLE `payments_metodopago`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `payments_pago`
--
ALTER TABLE `payments_pago`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `reserva_id` (`reserva_id`),
  ADD KEY `payments_pago_metodo_pago_id_62933a2a_fk_payments_metodopago_id` (`metodo_pago_id`);

--
-- Indices de la tabla `reservations_reserva`
--
ALTER TABLE `reservations_reserva`
  ADD PRIMARY KEY (`id`),
  ADD KEY `reservations_reserva_bar_id_45516871_fk_bars_gestorbar_id` (`bar_id`),
  ADD KEY `reservations_reserva_reservador_id_4af4822d_fk_accounts_` (`reservador_id`),
  ADD KEY `reservations_reserva_tipo_reserva_id_277a2b97_fk_reservati` (`tipo_reserva_id`),
  ADD KEY `reservations_reserva_evento_id_42b41bb9_fk_events_evento_id` (`evento_id`);

--
-- Indices de la tabla `reservations_reservabebida`
--
ALTER TABLE `reservations_reservabebida`
  ADD PRIMARY KEY (`id`),
  ADD KEY `reservations_reserva_bebida_id_ebbb3792_fk_drinks_be` (`bebida_id`),
  ADD KEY `reservations_reserva_reserva_id_cd0c879a_fk_reservati` (`reserva_id`);

--
-- Indices de la tabla `reservations_tiporeserva`
--
ALTER TABLE `reservations_tiporeserva`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `accounts_reservador`
--
ALTER TABLE `accounts_reservador`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT de la tabla `accounts_tipousuario`
--
ALTER TABLE `accounts_tipousuario`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT de la tabla `accounts_usuario`
--
ALTER TABLE `accounts_usuario`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=28;

--
-- AUTO_INCREMENT de la tabla `accounts_usuario_groups`
--
ALTER TABLE `accounts_usuario_groups`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `accounts_usuario_user_permissions`
--
ALTER TABLE `accounts_usuario_user_permissions`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=101;

--
-- AUTO_INCREMENT de la tabla `bars_gestorbar`
--
ALTER TABLE `bars_gestorbar`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=17;

--
-- AUTO_INCREMENT de la tabla `bars_localidad`
--
ALTER TABLE `bars_localidad`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=22;

--
-- AUTO_INCREMENT de la tabla `bars_tipomusica`
--
ALTER TABLE `bars_tipomusica`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- AUTO_INCREMENT de la tabla `bars_ubicacion`
--
ALTER TABLE `bars_ubicacion`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=15;

--
-- AUTO_INCREMENT de la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=26;

--
-- AUTO_INCREMENT de la tabla `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=42;

--
-- AUTO_INCREMENT de la tabla `drinks_bebidabar`
--
ALTER TABLE `drinks_bebidabar`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=22;

--
-- AUTO_INCREMENT de la tabla `drinks_marca`
--
ALTER TABLE `drinks_marca`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=715;

--
-- AUTO_INCREMENT de la tabla `drinks_tipobebida`
--
ALTER TABLE `drinks_tipobebida`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=22;

--
-- AUTO_INCREMENT de la tabla `events_categoriaevento`
--
ALTER TABLE `events_categoriaevento`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=23;

--
-- AUTO_INCREMENT de la tabla `events_evento`
--
ALTER TABLE `events_evento`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=26;

--
-- AUTO_INCREMENT de la tabla `payments_metodopago`
--
ALTER TABLE `payments_metodopago`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT de la tabla `payments_pago`
--
ALTER TABLE `payments_pago`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=37;

--
-- AUTO_INCREMENT de la tabla `reservations_reserva`
--
ALTER TABLE `reservations_reserva`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=188;

--
-- AUTO_INCREMENT de la tabla `reservations_reservabebida`
--
ALTER TABLE `reservations_reservabebida`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `reservations_tiporeserva`
--
ALTER TABLE `reservations_tiporeserva`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `accounts_reservador`
--
ALTER TABLE `accounts_reservador`
  ADD CONSTRAINT `accounts_reservador_usuario_id_d236fd10_fk_accounts_usuario_id` FOREIGN KEY (`usuario_id`) REFERENCES `accounts_usuario` (`id`);

--
-- Filtros para la tabla `accounts_usuario`
--
ALTER TABLE `accounts_usuario`
  ADD CONSTRAINT `accounts_usuario_tipo_usuario_id_96c0317a_fk_accounts_` FOREIGN KEY (`tipo_usuario_id`) REFERENCES `accounts_tipousuario` (`id`);

--
-- Filtros para la tabla `accounts_usuario_groups`
--
ALTER TABLE `accounts_usuario_groups`
  ADD CONSTRAINT `accounts_usuario_gro_usuario_id_8eb16911_fk_accounts_` FOREIGN KEY (`usuario_id`) REFERENCES `accounts_usuario` (`id`),
  ADD CONSTRAINT `accounts_usuario_groups_group_id_81d91a41_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Filtros para la tabla `accounts_usuario_user_permissions`
--
ALTER TABLE `accounts_usuario_user_permissions`
  ADD CONSTRAINT `accounts_usuario_use_permission_id_3de42c14_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `accounts_usuario_use_usuario_id_d048ad71_fk_accounts_` FOREIGN KEY (`usuario_id`) REFERENCES `accounts_usuario` (`id`);

--
-- Filtros para la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Filtros para la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Filtros para la tabla `bars_gestorbar`
--
ALTER TABLE `bars_gestorbar`
  ADD CONSTRAINT `bars_gestorbar_tipo_musica_id_4f078e2a_fk_bars_tipomusica_id` FOREIGN KEY (`tipo_musica_id`) REFERENCES `bars_tipomusica` (`id`),
  ADD CONSTRAINT `bars_gestorbar_usuario_id_aad9c500_fk_accounts_usuario_id` FOREIGN KEY (`usuario_id`) REFERENCES `accounts_usuario` (`id`);

--
-- Filtros para la tabla `bars_ubicacion`
--
ALTER TABLE `bars_ubicacion`
  ADD CONSTRAINT `bars_ubicacion_bar_id_7860598e_fk_bars_gestorbar_id` FOREIGN KEY (`bar_id`) REFERENCES `bars_gestorbar` (`id`),
  ADD CONSTRAINT `bars_ubicacion_localidad_id_b604709c_fk_bars_localidad_id` FOREIGN KEY (`localidad_id`) REFERENCES `bars_localidad` (`id`);

--
-- Filtros para la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_accounts_usuario_id` FOREIGN KEY (`user_id`) REFERENCES `accounts_usuario` (`id`);

--
-- Filtros para la tabla `drinks_bebidabar`
--
ALTER TABLE `drinks_bebidabar`
  ADD CONSTRAINT `drinks_bebidabar_bar_id_67f842c7_fk_bars_gestorbar_id` FOREIGN KEY (`bar_id`) REFERENCES `bars_gestorbar` (`id`),
  ADD CONSTRAINT `drinks_bebidabar_marca_id_47573e54_fk_drinks_marca_id` FOREIGN KEY (`marca_id`) REFERENCES `drinks_marca` (`id`);

--
-- Filtros para la tabla `drinks_marca`
--
ALTER TABLE `drinks_marca`
  ADD CONSTRAINT `drinks_marca_tipo_bebida_id_4d3dec28_fk_drinks_tipobebida_id` FOREIGN KEY (`tipo_bebida_id`) REFERENCES `drinks_tipobebida` (`id`);

--
-- Filtros para la tabla `events_evento`
--
ALTER TABLE `events_evento`
  ADD CONSTRAINT `events_evento_bar_id_f8653ed0_fk_bars_gestorbar_id` FOREIGN KEY (`bar_id`) REFERENCES `bars_gestorbar` (`id`),
  ADD CONSTRAINT `events_evento_categoria_id_c0fdd161_fk_events_categoriaevento_id` FOREIGN KEY (`categoria_id`) REFERENCES `events_categoriaevento` (`id`);

--
-- Filtros para la tabla `payments_pago`
--
ALTER TABLE `payments_pago`
  ADD CONSTRAINT `payments_pago_metodo_pago_id_62933a2a_fk_payments_metodopago_id` FOREIGN KEY (`metodo_pago_id`) REFERENCES `payments_metodopago` (`id`),
  ADD CONSTRAINT `payments_pago_reserva_id_e1cff118_fk_reservations_reserva_id` FOREIGN KEY (`reserva_id`) REFERENCES `reservations_reserva` (`id`);

--
-- Filtros para la tabla `reservations_reserva`
--
ALTER TABLE `reservations_reserva`
  ADD CONSTRAINT `reservations_reserva_bar_id_45516871_fk_bars_gestorbar_id` FOREIGN KEY (`bar_id`) REFERENCES `bars_gestorbar` (`id`),
  ADD CONSTRAINT `reservations_reserva_evento_id_42b41bb9_fk_events_evento_id` FOREIGN KEY (`evento_id`) REFERENCES `events_evento` (`id`),
  ADD CONSTRAINT `reservations_reserva_reservador_id_4af4822d_fk_accounts_` FOREIGN KEY (`reservador_id`) REFERENCES `accounts_reservador` (`id`),
  ADD CONSTRAINT `reservations_reserva_tipo_reserva_id_277a2b97_fk_reservati` FOREIGN KEY (`tipo_reserva_id`) REFERENCES `reservations_tiporeserva` (`id`);

--
-- Filtros para la tabla `reservations_reservabebida`
--
ALTER TABLE `reservations_reservabebida`
  ADD CONSTRAINT `reservations_reserva_bebida_id_ebbb3792_fk_drinks_be` FOREIGN KEY (`bebida_id`) REFERENCES `drinks_bebidabar` (`id`),
  ADD CONSTRAINT `reservations_reserva_reserva_id_cd0c879a_fk_reservati` FOREIGN KEY (`reserva_id`) REFERENCES `reservations_reserva` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
