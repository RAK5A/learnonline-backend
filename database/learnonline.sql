-- LearnOnline full export (SQLite): schema plus demo data.
-- Import into a new, empty database. See "Database files" in README.md.

BEGIN TRANSACTION;
CREATE TABLE "auth_group" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "name" varchar(150) NOT NULL UNIQUE);
INSERT INTO "auth_group" VALUES(1,'Student');
INSERT INTO "auth_group" VALUES(2,'Instructor');
CREATE TABLE "auth_group_permissions" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "group_id" integer NOT NULL REFERENCES "auth_group" ("id") DEFERRABLE INITIALLY DEFERRED, "permission_id" integer NOT NULL REFERENCES "auth_permission" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "auth_group_permissions" VALUES(1,2,28);
INSERT INTO "auth_group_permissions" VALUES(2,2,29);
INSERT INTO "auth_group_permissions" VALUES(3,2,30);
INSERT INTO "auth_group_permissions" VALUES(4,2,31);
INSERT INTO "auth_group_permissions" VALUES(5,2,32);
INSERT INTO "auth_group_permissions" VALUES(6,2,33);
INSERT INTO "auth_group_permissions" VALUES(7,2,34);
INSERT INTO "auth_group_permissions" VALUES(8,2,36);
INSERT INTO "auth_group_permissions" VALUES(9,2,37);
INSERT INTO "auth_group_permissions" VALUES(10,2,38);
INSERT INTO "auth_group_permissions" VALUES(11,2,39);
INSERT INTO "auth_group_permissions" VALUES(12,2,40);
INSERT INTO "auth_group_permissions" VALUES(13,2,41);
INSERT INTO "auth_group_permissions" VALUES(14,2,42);
INSERT INTO "auth_group_permissions" VALUES(15,2,43);
INSERT INTO "auth_group_permissions" VALUES(16,2,44);
INSERT INTO "auth_group_permissions" VALUES(17,2,45);
INSERT INTO "auth_group_permissions" VALUES(18,2,46);
INSERT INTO "auth_group_permissions" VALUES(19,2,47);
INSERT INTO "auth_group_permissions" VALUES(20,2,48);
INSERT INTO "auth_group_permissions" VALUES(21,2,52);
INSERT INTO "auth_group_permissions" VALUES(22,2,53);
INSERT INTO "auth_group_permissions" VALUES(23,2,54);
INSERT INTO "auth_group_permissions" VALUES(24,2,55);
INSERT INTO "auth_group_permissions" VALUES(25,2,56);
INSERT INTO "auth_group_permissions" VALUES(26,2,60);
INSERT INTO "auth_group_permissions" VALUES(27,2,64);
INSERT INTO "auth_group_permissions" VALUES(28,2,65);
INSERT INTO "auth_group_permissions" VALUES(29,2,66);
INSERT INTO "auth_group_permissions" VALUES(30,2,67);
INSERT INTO "auth_group_permissions" VALUES(31,2,68);
CREATE TABLE "auth_permission" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "content_type_id" integer NOT NULL REFERENCES "django_content_type" ("id") DEFERRABLE INITIALLY DEFERRED, "codename" varchar(100) NOT NULL, "name" varchar(255) NOT NULL);
INSERT INTO "auth_permission" VALUES(1,1,'add_logentry','Can add log entry');
INSERT INTO "auth_permission" VALUES(2,1,'change_logentry','Can change log entry');
INSERT INTO "auth_permission" VALUES(3,1,'delete_logentry','Can delete log entry');
INSERT INTO "auth_permission" VALUES(4,1,'view_logentry','Can view log entry');
INSERT INTO "auth_permission" VALUES(5,3,'add_permission','Can add permission');
INSERT INTO "auth_permission" VALUES(6,3,'change_permission','Can change permission');
INSERT INTO "auth_permission" VALUES(7,3,'delete_permission','Can delete permission');
INSERT INTO "auth_permission" VALUES(8,3,'view_permission','Can view permission');
INSERT INTO "auth_permission" VALUES(9,2,'add_group','Can add group');
INSERT INTO "auth_permission" VALUES(10,2,'change_group','Can change group');
INSERT INTO "auth_permission" VALUES(11,2,'delete_group','Can delete group');
INSERT INTO "auth_permission" VALUES(12,2,'view_group','Can view group');
INSERT INTO "auth_permission" VALUES(13,4,'add_user','Can add user');
INSERT INTO "auth_permission" VALUES(14,4,'change_user','Can change user');
INSERT INTO "auth_permission" VALUES(15,4,'delete_user','Can delete user');
INSERT INTO "auth_permission" VALUES(16,4,'view_user','Can view user');
INSERT INTO "auth_permission" VALUES(17,5,'add_contenttype','Can add content type');
INSERT INTO "auth_permission" VALUES(18,5,'change_contenttype','Can change content type');
INSERT INTO "auth_permission" VALUES(19,5,'delete_contenttype','Can delete content type');
INSERT INTO "auth_permission" VALUES(20,5,'view_contenttype','Can view content type');
INSERT INTO "auth_permission" VALUES(21,6,'add_session','Can add session');
INSERT INTO "auth_permission" VALUES(22,6,'change_session','Can change session');
INSERT INTO "auth_permission" VALUES(23,6,'delete_session','Can delete session');
INSERT INTO "auth_permission" VALUES(24,6,'view_session','Can view session');
INSERT INTO "auth_permission" VALUES(25,9,'add_category','Can add category');
INSERT INTO "auth_permission" VALUES(26,9,'change_category','Can change category');
INSERT INTO "auth_permission" VALUES(27,9,'delete_category','Can delete category');
INSERT INTO "auth_permission" VALUES(28,9,'view_category','Can view category');
INSERT INTO "auth_permission" VALUES(29,16,'add_question','Can add question');
INSERT INTO "auth_permission" VALUES(30,16,'change_question','Can change question');
INSERT INTO "auth_permission" VALUES(31,16,'delete_question','Can delete question');
INSERT INTO "auth_permission" VALUES(32,16,'view_question','Can view question');
INSERT INTO "auth_permission" VALUES(33,11,'add_course','Can add course');
INSERT INTO "auth_permission" VALUES(34,11,'change_course','Can change course');
INSERT INTO "auth_permission" VALUES(35,11,'delete_course','Can delete course');
INSERT INTO "auth_permission" VALUES(36,11,'view_course','Can view course');
INSERT INTO "auth_permission" VALUES(37,13,'add_lesson','Can add lesson');
INSERT INTO "auth_permission" VALUES(38,13,'change_lesson','Can change lesson');
INSERT INTO "auth_permission" VALUES(39,13,'delete_lesson','Can delete lesson');
INSERT INTO "auth_permission" VALUES(40,13,'view_lesson','Can view lesson');
INSERT INTO "auth_permission" VALUES(41,10,'add_choice','Can add choice');
INSERT INTO "auth_permission" VALUES(42,10,'change_choice','Can change choice');
INSERT INTO "auth_permission" VALUES(43,10,'delete_choice','Can delete choice');
INSERT INTO "auth_permission" VALUES(44,10,'view_choice','Can view choice');
INSERT INTO "auth_permission" VALUES(45,17,'add_quiz','Can add quiz');
INSERT INTO "auth_permission" VALUES(46,17,'change_quiz','Can change quiz');
INSERT INTO "auth_permission" VALUES(47,17,'delete_quiz','Can delete quiz');
INSERT INTO "auth_permission" VALUES(48,17,'view_quiz','Can view quiz');
INSERT INTO "auth_permission" VALUES(49,8,'add_attempt','Can add attempt');
INSERT INTO "auth_permission" VALUES(50,8,'change_attempt','Can change attempt');
INSERT INTO "auth_permission" VALUES(51,8,'delete_attempt','Can delete attempt');
INSERT INTO "auth_permission" VALUES(52,8,'view_attempt','Can view attempt');
INSERT INTO "auth_permission" VALUES(53,18,'add_unit','Can add unit');
INSERT INTO "auth_permission" VALUES(54,18,'change_unit','Can change unit');
INSERT INTO "auth_permission" VALUES(55,18,'delete_unit','Can delete unit');
INSERT INTO "auth_permission" VALUES(56,18,'view_unit','Can view unit');
INSERT INTO "auth_permission" VALUES(57,12,'add_enrollment','Can add enrollment');
INSERT INTO "auth_permission" VALUES(58,12,'change_enrollment','Can change enrollment');
INSERT INTO "auth_permission" VALUES(59,12,'delete_enrollment','Can delete enrollment');
INSERT INTO "auth_permission" VALUES(60,12,'view_enrollment','Can view enrollment');
INSERT INTO "auth_permission" VALUES(61,15,'add_lessonprogress','Can add lesson progress');
INSERT INTO "auth_permission" VALUES(62,15,'change_lessonprogress','Can change lesson progress');
INSERT INTO "auth_permission" VALUES(63,15,'delete_lessonprogress','Can delete lesson progress');
INSERT INTO "auth_permission" VALUES(64,15,'view_lessonprogress','Can view lesson progress');
INSERT INTO "auth_permission" VALUES(65,14,'add_lessonimage','Can add lesson image');
INSERT INTO "auth_permission" VALUES(66,14,'change_lessonimage','Can change lesson image');
INSERT INTO "auth_permission" VALUES(67,14,'delete_lessonimage','Can delete lesson image');
INSERT INTO "auth_permission" VALUES(68,14,'view_lessonimage','Can view lesson image');
INSERT INTO "auth_permission" VALUES(69,7,'add_adminaction','Can add admin action');
INSERT INTO "auth_permission" VALUES(70,7,'change_adminaction','Can change admin action');
INSERT INTO "auth_permission" VALUES(71,7,'delete_adminaction','Can delete admin action');
INSERT INTO "auth_permission" VALUES(72,7,'view_adminaction','Can view admin action');
CREATE TABLE "auth_user" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "password" varchar(128) NOT NULL, "last_login" datetime NULL, "is_superuser" bool NOT NULL, "username" varchar(150) NOT NULL UNIQUE, "last_name" varchar(150) NOT NULL, "email" varchar(254) NOT NULL, "is_staff" bool NOT NULL, "is_active" bool NOT NULL, "date_joined" datetime NOT NULL, "first_name" varchar(150) NOT NULL);
INSERT INTO "auth_user" VALUES(1,'pbkdf2_sha256$1500000$2dgORQAxoCLM6RyazLnfd7$DFnfzZW7K0a868JGWLAsO9oGFZmlz/2VKAZ5aJAoiiI=',NULL,0,'demo_instructor','Instructor','demo_instructor@example.com',1,1,'2026-12-28 17:32:53.441800','Demo');
INSERT INTO "auth_user" VALUES(2,'pbkdf2_sha256$1500000$PKtcrEPYNI8TgI0JnZaBVN$jPfNvusXFHn9RzP5BBdesLPyS+DFTMYeTq7BgyPXQNo=',NULL,0,'demo_student','Student','demo_student@example.com',0,1,'2026-12-28 17:32:54.066379','Demo');
CREATE TABLE "auth_user_groups" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "user_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "group_id" integer NOT NULL REFERENCES "auth_group" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "auth_user_groups" VALUES(1,1,2);
INSERT INTO "auth_user_groups" VALUES(2,2,1);
CREATE TABLE "auth_user_user_permissions" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "user_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "permission_id" integer NOT NULL REFERENCES "auth_permission" ("id") DEFERRABLE INITIALLY DEFERRED);
CREATE TABLE "courses_adminaction" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "action" varchar(200) NOT NULL, "target" varchar(200) NOT NULL, "created_at" datetime NOT NULL, "actor_id" integer NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED);
CREATE TABLE "courses_attempt" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "score" integer unsigned NOT NULL CHECK ("score" >= 0), "total" integer unsigned NOT NULL CHECK ("total" >= 0), "taken_at" datetime NOT NULL, "student_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "quiz_id" bigint NOT NULL REFERENCES "courses_quiz" ("id") DEFERRABLE INITIALLY DEFERRED);
CREATE TABLE "courses_category" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "name" varchar(100) NOT NULL UNIQUE);
INSERT INTO "courses_category" VALUES(1,'Programming');
INSERT INTO "courses_category" VALUES(2,'Web Development');
INSERT INTO "courses_category" VALUES(3,'Data Science');
INSERT INTO "courses_category" VALUES(4,'Design');
INSERT INTO "courses_category" VALUES(5,'IT Fundamentals');
CREATE TABLE "courses_choice" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "text" varchar(200) NOT NULL, "is_correct" bool NOT NULL, "question_id" bigint NOT NULL REFERENCES "courses_question" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "courses_choice" VALUES(1,'show()',0,1);
INSERT INTO "courses_choice" VALUES(2,'print()',1,1);
INSERT INTO "courses_choice" VALUES(3,'echo()',0,1);
INSERT INTO "courses_choice" VALUES(4,'Readable code',1,2);
INSERT INTO "courses_choice" VALUES(5,'Needing no computer',0,2);
INSERT INTO "courses_choice" VALUES(6,'Being only for games',0,2);
INSERT INTO "courses_choice" VALUES(7,'age = 20',1,3);
INSERT INTO "courses_choice" VALUES(8,'var age 20',0,3);
INSERT INTO "courses_choice" VALUES(9,'int age := 20',0,3);
INSERT INTO "courses_choice" VALUES(10,'int',0,4);
INSERT INTO "courses_choice" VALUES(11,'bool',0,4);
INSERT INTO "courses_choice" VALUES(12,'str',1,4);
INSERT INTO "courses_choice" VALUES(13,'Semicolons',0,5);
INSERT INTO "courses_choice" VALUES(14,'Curly braces',0,5);
INSERT INTO "courses_choice" VALUES(15,'Indentation',1,5);
INSERT INTO "courses_choice" VALUES(16,'then',0,6);
INSERT INTO "courses_choice" VALUES(17,'elif',1,6);
INSERT INTO "courses_choice" VALUES(18,'elseif',0,6);
INSERT INTO "courses_choice" VALUES(19,'if',0,7);
INSERT INTO "courses_choice" VALUES(20,'def',0,7);
INSERT INTO "courses_choice" VALUES(21,'for',1,7);
INSERT INTO "courses_choice" VALUES(22,'When its condition becomes false',1,8);
INSERT INTO "courses_choice" VALUES(23,'After exactly 10 runs',0,8);
INSERT INTO "courses_choice" VALUES(24,'Never',0,8);
INSERT INTO "courses_choice" VALUES(25,'func',0,9);
INSERT INTO "courses_choice" VALUES(26,'def',1,9);
INSERT INTO "courses_choice" VALUES(27,'function',0,9);
INSERT INTO "courses_choice" VALUES(28,'Prints the value',0,10);
INSERT INTO "courses_choice" VALUES(29,'Sends a value back to the caller',1,10);
INSERT INTO "courses_choice" VALUES(30,'Deletes the function',0,10);
INSERT INTO "courses_choice" VALUES(31,'A database',0,11);
INSERT INTO "courses_choice" VALUES(32,'A compiler',0,11);
INSERT INTO "courses_choice" VALUES(33,'A request',1,11);
INSERT INTO "courses_choice" VALUES(34,'A password',0,12);
INSERT INTO "courses_choice" VALUES(35,'A response, often HTML',1,12);
INSERT INTO "courses_choice" VALUES(36,'A new browser',0,12);
INSERT INTO "courses_choice" VALUES(37,'SQL',0,13);
INSERT INTO "courses_choice" VALUES(38,'CSS',0,13);
INSERT INTO "courses_choice" VALUES(39,'HTML',1,13);
INSERT INTO "courses_choice" VALUES(40,'<a>',1,14);
INSERT INTO "courses_choice" VALUES(41,'<h1>',0,14);
INSERT INTO "courses_choice" VALUES(42,'<p>',0,14);
INSERT INTO "courses_choice" VALUES(43,'CSS',1,15);
INSERT INTO "courses_choice" VALUES(44,'Python',0,15);
INSERT INTO "courses_choice" VALUES(45,'HTML',0,15);
INSERT INTO "courses_choice" VALUES(46,'The property',0,16);
INSERT INTO "courses_choice" VALUES(47,'The selector',1,16);
INSERT INTO "courses_choice" VALUES(48,'The value',0,16);
INSERT INTO "courses_choice" VALUES(49,'Only choosing colors',0,17);
INSERT INTO "courses_choice" VALUES(50,'Making it interactive',1,17);
INSERT INTO "courses_choice" VALUES(51,'Replacing HTML',0,17);
INSERT INTO "courses_choice" VALUES(52,'let',0,18);
INSERT INTO "courses_choice" VALUES(53,'var',0,18);
INSERT INTO "courses_choice" VALUES(54,'const',1,18);
INSERT INTO "courses_choice" VALUES(55,'The speed of your computer',0,19);
INSERT INTO "courses_choice" VALUES(56,'Your passwords',0,19);
INSERT INTO "courses_choice" VALUES(57,'The history of changes to files',1,19);
INSERT INTO "courses_choice" VALUES(58,'A text editor',0,20);
INSERT INTO "courses_choice" VALUES(59,'A website that stores Git projects online',1,20);
INSERT INTO "courses_choice" VALUES(60,'A programming language',0,20);
INSERT INTO "courses_choice" VALUES(61,'Only on GitHub',0,21);
INSERT INTO "courses_choice" VALUES(62,'On your own computer',1,21);
INSERT INTO "courses_choice" VALUES(63,'Only on a phone',0,21);
INSERT INTO "courses_choice" VALUES(64,'git commit',0,22);
INSERT INTO "courses_choice" VALUES(65,'git start',0,22);
INSERT INTO "courses_choice" VALUES(66,'git init',1,22);
INSERT INTO "courses_choice" VALUES(67,'Uploads files to GitHub',0,23);
INSERT INTO "courses_choice" VALUES(68,'Deletes old versions',0,23);
INSERT INTO "courses_choice" VALUES(69,'Chooses changes for the next commit',1,23);
INSERT INTO "courses_choice" VALUES(70,'Fix wrong total in cart',1,24);
INSERT INTO "courses_choice" VALUES(71,'asdf',0,24);
INSERT INTO "courses_choice" VALUES(72,'stuff',0,24);
INSERT INTO "courses_choice" VALUES(73,'git push',0,25);
INSERT INTO "courses_choice" VALUES(74,'git init',0,25);
INSERT INTO "courses_choice" VALUES(75,'git status',1,25);
INSERT INTO "courses_choice" VALUES(76,'git add',0,26);
INSERT INTO "courses_choice" VALUES(77,'git log',1,26);
INSERT INTO "courses_choice" VALUES(78,'git clone',0,26);
INSERT INTO "courses_choice" VALUES(79,'The size of the project',0,27);
INSERT INTO "courses_choice" VALUES(80,'Who is online',0,27);
INSERT INTO "courses_choice" VALUES(81,'The exact lines that changed',1,27);
INSERT INTO "courses_choice" VALUES(82,'To work without breaking the main version',1,28);
INSERT INTO "courses_choice" VALUES(83,'To delete history',0,28);
INSERT INTO "courses_choice" VALUES(84,'To make files smaller',0,28);
INSERT INTO "courses_choice" VALUES(85,'git init',0,29);
INSERT INTO "courses_choice" VALUES(86,'git status',0,29);
INSERT INTO "courses_choice" VALUES(87,'git merge',1,29);
INSERT INTO "courses_choice" VALUES(88,'Copies the project to GitHub',0,30);
INSERT INTO "courses_choice" VALUES(89,'Cancels the last commit',0,30);
INSERT INTO "courses_choice" VALUES(90,'Creates a new branch',1,30);
INSERT INTO "courses_choice" VALUES(91,'git pull',0,31);
INSERT INTO "courses_choice" VALUES(92,'git push',1,31);
INSERT INTO "courses_choice" VALUES(93,'git diff',0,31);
INSERT INTO "courses_choice" VALUES(94,'git merge',0,32);
INSERT INTO "courses_choice" VALUES(95,'git add',0,32);
INSERT INTO "courses_choice" VALUES(96,'git clone',1,32);
INSERT INTO "courses_choice" VALUES(97,'A commit message',0,33);
INSERT INTO "courses_choice" VALUES(98,'A copy of the repository stored elsewhere',1,33);
INSERT INTO "courses_choice" VALUES(99,'A deleted file',0,33);
INSERT INTO "courses_choice" VALUES(100,'README.md',0,34);
INSERT INTO "courses_choice" VALUES(101,'index.html',0,34);
INSERT INTO "courses_choice" VALUES(102,'.gitignore',1,34);
INSERT INTO "courses_choice" VALUES(103,'style.css',0,35);
INSERT INTO "courses_choice" VALUES(104,'.env with passwords',1,35);
INSERT INTO "courses_choice" VALUES(105,'README.md',0,35);
INSERT INTO "courses_choice" VALUES(106,'Only delete the file',0,36);
INSERT INTO "courses_choice" VALUES(107,'Change the password',1,36);
INSERT INTO "courses_choice" VALUES(108,'Nothing',0,36);
INSERT INTO "courses_choice" VALUES(109,'One student',1,37);
INSERT INTO "courses_choice" VALUES(110,'All the names',0,37);
INSERT INTO "courses_choice" VALUES(111,'The whole database',0,37);
INSERT INTO "courses_choice" VALUES(112,'It is always a name',0,38);
INSERT INTO "courses_choice" VALUES(113,'It is always empty',0,38);
INSERT INTO "courses_choice" VALUES(114,'It is different for every row',1,38);
INSERT INTO "courses_choice" VALUES(115,'A database',0,39);
INSERT INTO "courses_choice" VALUES(116,'A column',1,39);
INSERT INTO "courses_choice" VALUES(117,'A row',0,39);
INSERT INTO "courses_choice" VALUES(118,'DELETE',0,40);
INSERT INTO "courses_choice" VALUES(119,'SELECT',1,40);
INSERT INTO "courses_choice" VALUES(120,'PRINT',0,40);
INSERT INTO "courses_choice" VALUES(121,'Multiply',0,41);
INSERT INTO "courses_choice" VALUES(122,'Every column',1,41);
INSERT INTO "courses_choice" VALUES(123,'Only the first row',0,41);
INSERT INTO "courses_choice" VALUES(124,'TABLE',0,42);
INSERT INTO "courses_choice" VALUES(125,'WITH',0,42);
INSERT INTO "courses_choice" VALUES(126,'FROM',1,42);
INSERT INTO "courses_choice" VALUES(127,'FROM',0,43);
INSERT INTO "courses_choice" VALUES(128,'ORDER BY',0,43);
INSERT INTO "courses_choice" VALUES(129,'WHERE',1,43);
INSERT INTO "courses_choice" VALUES(130,'Sorts from highest to lowest',1,44);
INSERT INTO "courses_choice" VALUES(131,'Sorts from lowest to highest',0,44);
INSERT INTO "courses_choice" VALUES(132,'Deletes low scores',0,44);
INSERT INTO "courses_choice" VALUES(133,'city = ''Siem Reap''',1,45);
INSERT INTO "courses_choice" VALUES(134,'city = Siem Reap',0,45);
INSERT INTO "courses_choice" VALUES(135,'city is (Siem Reap)',0,45);
INSERT INTO "courses_choice" VALUES(136,'UPDATE',0,46);
INSERT INTO "courses_choice" VALUES(137,'INSERT',1,46);
INSERT INTO "courses_choice" VALUES(138,'SELECT',0,46);
INSERT INTO "courses_choice" VALUES(139,'Every row is deleted',1,47);
INSERT INTO "courses_choice" VALUES(140,'Nothing happens',0,47);
INSERT INTO "courses_choice" VALUES(141,'Only the first row is deleted',0,47);
INSERT INTO "courses_choice" VALUES(142,'INSERT',0,48);
INSERT INTO "courses_choice" VALUES(143,'ORDER BY',0,48);
INSERT INTO "courses_choice" VALUES(144,'UPDATE',1,48);
INSERT INTO "courses_choice" VALUES(145,'MAX',0,49);
INSERT INTO "courses_choice" VALUES(146,'COUNT',1,49);
INSERT INTO "courses_choice" VALUES(147,'SUM',0,49);
INSERT INTO "courses_choice" VALUES(148,'Deletes repeated cities',0,50);
INSERT INTO "courses_choice" VALUES(149,'Renames the city column',0,50);
INSERT INTO "courses_choice" VALUES(150,'Calculates once for each city',1,50);
INSERT INTO "courses_choice" VALUES(151,'The highest score',0,51);
INSERT INTO "courses_choice" VALUES(152,'The number of scores',0,51);
INSERT INTO "courses_choice" VALUES(153,'The average score',1,51);
INSERT INTO "courses_choice" VALUES(154,'A sorted list',0,52);
INSERT INTO "courses_choice" VALUES(155,'The id of a row in another table',1,52);
INSERT INTO "courses_choice" VALUES(156,'A password',0,52);
INSERT INTO "courses_choice" VALUES(157,'SPLIT',0,53);
INSERT INTO "courses_choice" VALUES(158,'WHERE',0,53);
INSERT INTO "courses_choice" VALUES(159,'JOIN',1,53);
INSERT INTO "courses_choice" VALUES(160,'So it takes longer to read',0,54);
INSERT INTO "courses_choice" VALUES(161,'So it cannot be changed',0,54);
INSERT INTO "courses_choice" VALUES(162,'So the same fact is not stored twice',1,54);
INSERT INTO "courses_choice" VALUES(163,'A new computer',0,55);
INSERT INTO "courses_choice" VALUES(164,'A clear question',1,55);
INSERT INTO "courses_choice" VALUES(165,'A colorful chart',0,55);
INSERT INTO "courses_choice" VALUES(166,'Did sales grow from May to June?',1,56);
INSERT INTO "courses_choice" VALUES(167,'What about sales?',0,56);
INSERT INTO "courses_choice" VALUES(168,'Is business okay?',0,56);
INSERT INTO "courses_choice" VALUES(169,'Sharing the answer',0,57);
INSERT INTO "courses_choice" VALUES(170,'Cleaning it',1,57);
INSERT INTO "courses_choice" VALUES(171,'Deleting it',0,57);
INSERT INTO "courses_choice" VALUES(172,'Favorite color',0,58);
INSERT INTO "courses_choice" VALUES(173,'City',0,58);
INSERT INTO "courses_choice" VALUES(174,'Price',1,58);
INSERT INTO "courses_choice" VALUES(175,'Temperature',0,59);
INSERT INTO "courses_choice" VALUES(176,'Height',0,59);
INSERT INTO "courses_choice" VALUES(177,'Blood type',1,59);
INSERT INTO "courses_choice" VALUES(178,'They are secret',0,60);
INSERT INTO "courses_choice" VALUES(179,'They are labels, not amounts',1,60);
INSERT INTO "courses_choice" VALUES(180,'They are too long',0,60);
INSERT INTO "courses_choice" VALUES(181,'A missing value',0,61);
INSERT INTO "courses_choice" VALUES(182,'A very large number',0,61);
INSERT INTO "courses_choice" VALUES(183,'The same record entered more than once',1,61);
INSERT INTO "courses_choice" VALUES(184,'A category',0,62);
INSERT INTO "courses_choice" VALUES(185,'An impossible value',1,62);
INSERT INTO "courses_choice" VALUES(186,'A duplicate',0,62);
INSERT INTO "courses_choice" VALUES(187,'Invent a number',0,63);
INSERT INTO "courses_choice" VALUES(188,'Leave it out or ask, and note it',1,63);
INSERT INTO "courses_choice" VALUES(189,'Hide the problem',0,63);
INSERT INTO "courses_choice" VALUES(190,'The largest value',0,64);
INSERT INTO "courses_choice" VALUES(191,'The middle value after sorting',1,64);
INSERT INTO "courses_choice" VALUES(192,'The most common value',0,64);
INSERT INTO "courses_choice" VALUES(193,'6',0,65);
INSERT INTO "courses_choice" VALUES(194,'4',1,65);
INSERT INTO "courses_choice" VALUES(195,'12',0,65);
INSERT INTO "courses_choice" VALUES(196,'The mean',1,66);
INSERT INTO "courses_choice" VALUES(197,'The mode',0,66);
INSERT INTO "courses_choice" VALUES(198,'The median',0,66);
INSERT INTO "courses_choice" VALUES(199,'Scatter plot',0,67);
INSERT INTO "courses_choice" VALUES(200,'Pie chart',0,67);
INSERT INTO "courses_choice" VALUES(201,'Line chart',1,67);
INSERT INTO "courses_choice" VALUES(202,'Scatter plot',0,68);
INSERT INTO "courses_choice" VALUES(203,'Bar chart',1,68);
INSERT INTO "courses_choice" VALUES(204,'Pie chart with 50 slices',0,68);
INSERT INTO "courses_choice" VALUES(205,'Charts cannot start elsewhere',0,69);
INSERT INTO "courses_choice" VALUES(206,'Otherwise small differences look huge',1,69);
INSERT INTO "courses_choice" VALUES(207,'It uses less ink',0,69);
INSERT INTO "courses_choice" VALUES(208,'Two things change together',1,70);
INSERT INTO "courses_choice" VALUES(209,'Two things are the same',0,70);
INSERT INTO "courses_choice" VALUES(210,'One thing causes another',0,70);
INSERT INTO "courses_choice" VALUES(211,'Accidents sell ice cream',0,71);
INSERT INTO "courses_choice" VALUES(212,'Ice cream causes accidents',0,71);
INSERT INTO "courses_choice" VALUES(213,'Hot weather affects both',1,71);
INSERT INTO "courses_choice" VALUES(214,'always leads to',0,72);
INSERT INTO "courses_choice" VALUES(215,'is linked to',1,72);
INSERT INTO "courses_choice" VALUES(216,'causes',0,72);
INSERT INTO "courses_choice" VALUES(217,'User interface',1,73);
INSERT INTO "courses_choice" VALUES(218,'Useful image',0,73);
INSERT INTO "courses_choice" VALUES(219,'Universal internet',0,73);
INSERT INTO "courses_choice" VALUES(220,'A button',1,74);
INSERT INTO "courses_choice" VALUES(221,'The electricity bill',0,74);
INSERT INTO "courses_choice" VALUES(222,'The company name on a contract',0,74);
INSERT INTO "courses_choice" VALUES(223,'The same things look and work the same way',1,75);
INSERT INTO "courses_choice" VALUES(224,'Every page has a new style',0,75);
INSERT INTO "courses_choice" VALUES(225,'It never gets updated',0,75);
INSERT INTO "courses_choice" VALUES(226,'Makes pages load faster',0,76);
INSERT INTO "courses_choice" VALUES(227,'Shows what to look at first',1,76);
INSERT INTO "courses_choice" VALUES(228,'Hides mistakes',0,76);
INSERT INTO "courses_choice" VALUES(229,'Saving paper',0,77);
INSERT INTO "courses_choice" VALUES(230,'Filling with more ads',0,77);
INSERT INTO "courses_choice" VALUES(231,'Grouping items and making reading easier',1,77);
INSERT INTO "courses_choice" VALUES(232,'On different pages',0,78);
INSERT INTO "courses_choice" VALUES(233,'Far apart',0,78);
INSERT INTO "courses_choice" VALUES(234,'Close together',1,78);
INSERT INTO "courses_choice" VALUES(235,'The size of the text',0,79);
INSERT INTO "courses_choice" VALUES(236,'The number of colors used',0,79);
INSERT INTO "courses_choice" VALUES(237,'The difference between text and its background',1,79);
INSERT INTO "courses_choice" VALUES(238,'1 to 1',0,80);
INSERT INTO "courses_choice" VALUES(239,'4.5 to 1',1,80);
INSERT INTO "courses_choice" VALUES(240,'100 to 1',0,80);
INSERT INTO "courses_choice" VALUES(241,'Some people cannot tell colors apart',1,81);
INSERT INTO "courses_choice" VALUES(242,'Icons load faster',0,81);
INSERT INTO "courses_choice" VALUES(243,'Red is not allowed',0,81);
INSERT INTO "courses_choice" VALUES(244,'Create account',1,82);
INSERT INTO "courses_choice" VALUES(245,'Click',0,82);
INSERT INTO "courses_choice" VALUES(246,'OK',0,82);
INSERT INTO "courses_choice" VALUES(247,'Next to the field it is about',1,83);
INSERT INTO "courses_choice" VALUES(248,'On another page',0,83);
INSERT INTO "courses_choice" VALUES(249,'Nowhere',0,83);
INSERT INTO "courses_choice" VALUES(250,'Five',0,84);
INSERT INTO "courses_choice" VALUES(251,'One',1,84);
INSERT INTO "courses_choice" VALUES(252,'As many as possible',0,84);
INSERT INTO "courses_choice" VALUES(253,'The page adapts to the screen size',1,85);
INSERT INTO "courses_choice" VALUES(254,'The page answers emails',0,85);
INSERT INTO "courses_choice" VALUES(255,'The page only works on phones',0,85);
INSERT INTO "courses_choice" VALUES(256,'Sell phones first',0,86);
INSERT INTO "courses_choice" VALUES(257,'Design the small screen first',1,86);
INSERT INTO "courses_choice" VALUES(258,'Only build a phone app',0,86);
INSERT INTO "courses_choice" VALUES(259,'To fill empty space',0,87);
INSERT INTO "courses_choice" VALUES(260,'To use more battery',0,87);
INSERT INTO "courses_choice" VALUES(261,'So they are easy to tap',1,87);
INSERT INTO "courses_choice" VALUES(262,'Show them where to click',0,88);
INSERT INTO "courses_choice" VALUES(263,'Leave the room',0,88);
INSERT INTO "courses_choice" VALUES(264,'Watch and take notes',1,88);
INSERT INTO "courses_choice" VALUES(265,'Find a course and enroll in it',1,89);
INSERT INTO "courses_choice" VALUES(266,'Look at the logo for an hour',0,89);
INSERT INTO "courses_choice" VALUES(267,'Say that you like it',0,89);
INSERT INTO "courses_choice" VALUES(268,'The test is over',0,90);
INSERT INTO "courses_choice" VALUES(269,'The design needs work',1,90);
INSERT INTO "courses_choice" VALUES(270,'The tester is not smart',0,90);
INSERT INTO "courses_choice" VALUES(271,'The laptop becomes faster',0,91);
INSERT INTO "courses_choice" VALUES(272,'The adapter and the laptop may be damaged',1,91);
INSERT INTO "courses_choice" VALUES(273,'Nothing, all adapters are the same',0,91);
INSERT INTO "courses_choice" VALUES(274,'The paper tray',0,92);
INSERT INTO "courses_choice" VALUES(275,'The power supply',1,92);
INSERT INTO "courses_choice" VALUES(276,'The plastic cover',0,92);
INSERT INTO "courses_choice" VALUES(277,'On the paper package',0,93);
INSERT INTO "courses_choice" VALUES(278,'In the printer manual',1,93);
INSERT INTO "courses_choice" VALUES(279,'In the web browser',0,93);
INSERT INTO "courses_choice" VALUES(280,'Extra storage device',0,94);
INSERT INTO "courses_choice" VALUES(281,'Electronic system drive',0,94);
INSERT INTO "courses_choice" VALUES(282,'Electrostatic discharge',1,94);
INSERT INTO "courses_choice" VALUES(283,'At least 3 volts',0,95);
INSERT INTO "courses_choice" VALUES(284,'At least 30 volts',0,95);
INSERT INTO "courses_choice" VALUES(285,'At least 3,000 volts',1,95);
INSERT INTO "courses_choice" VALUES(286,'In antistatic bags',1,96);
INSERT INTO "courses_choice" VALUES(287,'In a metal box with other parts',0,96);
INSERT INTO "courses_choice" VALUES(288,'On a carpet',0,96);
INSERT INTO "courses_choice" VALUES(289,'Interprets and executes commands',1,97);
INSERT INTO "courses_choice" VALUES(290,'Stores files when the power is off',0,97);
INSERT INTO "courses_choice" VALUES(291,'Cools the computer',0,97);
INSERT INTO "courses_choice" VALUES(292,'In the socket',1,98);
INSERT INTO "courses_choice" VALUES(293,'On the processor',0,98);
INSERT INTO "courses_choice" VALUES(294,'On the power supply',0,98);
INSERT INTO "courses_choice" VALUES(295,'The motherboard and the processor',1,99);
INSERT INTO "courses_choice" VALUES(296,'The monitor and the keyboard',0,99);
INSERT INTO "courses_choice" VALUES(297,'The case and the fan',0,99);
INSERT INTO "courses_choice" VALUES(298,'The screen of the computer',0,100);
INSERT INTO "courses_choice" VALUES(299,'The brain of the printer',0,100);
INSERT INTO "courses_choice" VALUES(300,'The backbone of the computer',1,100);
INSERT INTO "courses_choice" VALUES(301,'Electrical pathways between components',1,101);
INSERT INTO "courses_choice" VALUES(302,'Programs that start the computer',0,101);
INSERT INTO "courses_choice" VALUES(303,'Fans that move air',0,101);
INSERT INTO "courses_choice" VALUES(304,'With sockets, expansion slots and ports',1,102);
INSERT INTO "courses_choice" VALUES(305,'With glue',0,102);
INSERT INTO "courses_choice" VALUES(306,'Only by the factory',0,102);
INSERT INTO "courses_choice" VALUES(307,'Expansion slots',1,103);
INSERT INTO "courses_choice" VALUES(308,'A keyboard',0,103);
INSERT INTO "courses_choice" VALUES(309,'A paper tray',0,103);
INSERT INTO "courses_choice" VALUES(310,'Built-in optical storage',0,104);
INSERT INTO "courses_choice" VALUES(311,'Binary internet operating service',0,104);
INSERT INTO "courses_choice" VALUES(312,'Basic input/output system',1,104);
INSERT INTO "courses_choice" VALUES(313,'HDMI',0,105);
INSERT INTO "courses_choice" VALUES(314,'SATA',1,105);
INSERT INTO "courses_choice" VALUES(315,'Audio jack',0,105);
INSERT INTO "courses_choice" VALUES(316,'How hardware interacts with the CPU and motherboard',1,106);
INSERT INTO "courses_choice" VALUES(317,'The size of the case',0,106);
INSERT INTO "courses_choice" VALUES(318,'The brightness of the screen',0,106);
INSERT INTO "courses_choice" VALUES(319,'USB ports and hard drives',0,107);
INSERT INTO "courses_choice" VALUES(320,'High-speed access to the RAM and video card',1,107);
INSERT INTO "courses_choice" VALUES(321,'The power button',0,107);
INSERT INTO "courses_choice" VALUES(322,'The Northbridge',0,108);
INSERT INTO "courses_choice" VALUES(323,'The heat sink',0,108);
INSERT INTO "courses_choice" VALUES(324,'The Southbridge',1,108);
INSERT INTO "courses_choice" VALUES(325,'Its size and shape',1,109);
INSERT INTO "courses_choice" VALUES(326,'Its speed',0,109);
INSERT INTO "courses_choice" VALUES(327,'Its color and price',0,109);
INSERT INTO "courses_choice" VALUES(328,'SATA',0,110);
INSERT INTO "courses_choice" VALUES(329,'Micro-ATX',1,110);
INSERT INTO "courses_choice" VALUES(330,'DDR4',0,110);
INSERT INTO "courses_choice" VALUES(331,'The size of the monitor',0,111);
INSERT INTO "courses_choice" VALUES(332,'The operating system language',0,111);
INSERT INTO "courses_choice" VALUES(333,'The shape of the case and the type of power supply',1,111);
INSERT INTO "courses_choice" VALUES(334,'It moves to the CPU',0,112);
INSERT INTO "courses_choice" VALUES(335,'It is printed',0,112);
INSERT INTO "courses_choice" VALUES(336,'It is lost',1,112);
INSERT INTO "courses_choice" VALUES(337,'SATA',0,113);
INSERT INTO "courses_choice" VALUES(338,'SO-DIMM',1,113);
INSERT INTO "courses_choice" VALUES(339,'DIMM',0,113);
INSERT INTO "courses_choice" VALUES(340,'Its notch is in a different place',1,114);
INSERT INTO "courses_choice" VALUES(341,'It is a different color',0,114);
INSERT INTO "courses_choice" VALUES(342,'It needs a bigger monitor',0,114);
INSERT INTO "courses_choice" VALUES(343,'Helps heat pass from the CPU to the heat sink',1,115);
INSERT INTO "courses_choice" VALUES(344,'Cleans the dust off the CPU',0,115);
INSERT INTO "courses_choice" VALUES(345,'Glues the fan to the case',0,115);
INSERT INTO "courses_choice" VALUES(346,'Dust makes the files bigger',0,116);
INSERT INTO "courses_choice" VALUES(347,'Dust uses up memory',0,116);
INSERT INTO "courses_choice" VALUES(348,'Dust blocks airflow',1,116);
INSERT INTO "courses_choice" VALUES(349,'In the hard drive',0,117);
INSERT INTO "courses_choice" VALUES(350,'At a radiator',1,117);
INSERT INTO "courses_choice" VALUES(351,'In the RAM',0,117);
INSERT INTO "courses_choice" VALUES(352,'The version of the operating system',0,118);
INSERT INTO "courses_choice" VALUES(353,'The form factor of the motherboard',1,118);
INSERT INTO "courses_choice" VALUES(354,'The brand of the monitor',0,118);
INSERT INTO "courses_choice" VALUES(355,'Mid tower',1,119);
INSERT INTO "courses_choice" VALUES(356,'Full tower',0,119);
INSERT INTO "courses_choice" VALUES(357,'Server rack',0,119);
INSERT INTO "courses_choice" VALUES(358,'Pour water on the vents',0,120);
INSERT INTO "courses_choice" VALUES(359,'Turn off the computer and unplug it',1,120);
INSERT INTO "courses_choice" VALUES(360,'Turn up the volume',0,120);
INSERT INTO "courses_choice" VALUES(361,'Changes AC power into DC power',1,121);
INSERT INTO "courses_choice" VALUES(362,'Changes DC power into AC power',0,121);
INSERT INTO "courses_choice" VALUES(363,'Stores your files',0,121);
INSERT INTO "courses_choice" VALUES(364,'SATA power',0,122);
INSERT INTO "courses_choice" VALUES(365,'6-pin PCIe',0,122);
INSERT INTO "courses_choice" VALUES(366,'24-pin ATX',1,122);
INSERT INTO "courses_choice" VALUES(367,'Replace the whole unit',1,123);
INSERT INTO "courses_choice" VALUES(368,'Keep using it',0,123);
INSERT INTO "courses_choice" VALUES(369,'Open it and repair it',0,123);
CREATE TABLE "courses_course" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "title" varchar(200) NOT NULL, "description" text NOT NULL, "created_at" datetime NOT NULL, "category_id" bigint NOT NULL REFERENCES "courses_category" ("id") DEFERRABLE INITIALLY DEFERRED, "instructor_id" integer NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "cover_image" varchar(100) NOT NULL, "status" varchar(10) NOT NULL, "review_note" text NOT NULL, "submitted_at" datetime NULL, "is_featured" bool NOT NULL);
INSERT INTO "courses_course" VALUES(1,'Python Basics','A friendly first course in Python: variables, decisions, loops and functions, with small examples you can run yourself.','2026-12-28 17:32:54.682287',1,1,'','published','',NULL,0);
INSERT INTO "courses_course" VALUES(2,'Web Development Basics','How websites work, and the three languages every web page is built from: HTML, CSS and JavaScript.','2026-12-28 17:32:54.691923',2,1,'','published','',NULL,0);
INSERT INTO "courses_course" VALUES(3,'Git and GitHub Basics','Save every version of your work, undo mistakes safely, and share code with a team using Git and GitHub.','2026-12-28 17:32:54.698366',1,1,'','published','',NULL,0);
INSERT INTO "courses_course" VALUES(4,'Databases and SQL','Learn how data is stored in tables, and how to find, add, change and combine it with SQL.','2026-12-28 17:32:54.711633',3,1,'','published','',NULL,0);
INSERT INTO "courses_course" VALUES(5,'Data Analysis for Beginners','Turn raw numbers into clear answers: ask good questions, clean your data, summarize it and choose the right chart.','2026-12-28 17:32:54.724213',3,1,'','published','',NULL,0);
INSERT INTO "courses_course" VALUES(6,'UI Design Basics','Design screens that look good and are easy to use: layout, color, text, buttons, forms and simple user testing.','2026-12-28 17:32:54.737227',4,1,'','published','',NULL,0);
INSERT INTO "courses_course" VALUES(7,'Computer Hardware Basic','Computer Hardware Basics course learn how to identify, connect, compare, and maintain the physical parts of a computer—moving from simple component recognition to practical troubleshooting.','2026-12-28 17:32:55.865685',5,1,'covers/what-are-the-main-components-of-a-computer-hardware-system-870x570-3844858452.jpg','published','','2026-12-18 08:38:23.065215',0);
CREATE TABLE "courses_enrollment" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "enrolled_at" datetime NOT NULL, "course_id" bigint NOT NULL REFERENCES "courses_course" ("id") DEFERRABLE INITIALLY DEFERRED, "student_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, CONSTRAINT "unique_enrollment" UNIQUE ("student_id", "course_id"));
CREATE TABLE "courses_lesson" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "title" varchar(200) NOT NULL, "content" text NOT NULL, "order" integer unsigned NOT NULL CHECK ("order" >= 0), "course_id" bigint NOT NULL REFERENCES "courses_course" ("id") DEFERRABLE INITIALLY DEFERRED, "unit_id" bigint NULL REFERENCES "courses_unit" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "courses_lesson" VALUES(1,'What is Python?','Python is a programming language known for **clean, readable code**.
It is used for websites, data analysis, automation and more.

**Why beginners like it:**
- The code reads almost like English.
- You can run one line at a time to experiment.
- A huge community means help is easy to find.

Your first program prints a message:

```python
print("Hello, LearnOnline!")
```',1,1,1);
INSERT INTO "courses_lesson" VALUES(2,'Variables and Types','A **variable** is a labeled box that stores a value.
You create one by giving it a value with `=`.

```python
name = "Dara"      # str (text)
age = 20           # int (whole number)
height = 1.72      # float (decimal number)
is_student = True  # bool (True or False)

print(name, "is", age, "years old")
```

**Key point:** Python works out the type by itself, so you never write it.
Use `type(age)` to check a value''s type.',2,1,1);
INSERT INTO "courses_lesson" VALUES(3,'Making Decisions with if','An `if` statement runs code **only when a condition is true**.
Python uses **indentation** (4 spaces) to show which lines belong inside.

```python
score = 75

if score >= 50:
    print("You passed!")
else:
    print("Try again.")
```

Use `elif` to check more conditions in order.',1,1,2);
INSERT INTO "courses_lesson" VALUES(4,'Loops','Loops **repeat** code so you don''t have to write it many times.

A `for` loop runs once for each item:

```python
fruits = ["mango", "banana", "durian"]
for fruit in fruits:
    print("I like", fruit)
```

A `while` loop runs **as long as** a condition stays true:

```python
count = 3
while count > 0:
    print(count)
    count = count - 1
print("Go!")
```',2,1,2);
INSERT INTO "courses_lesson" VALUES(5,'Functions','A **function** is a reusable block of code with a name.
Define it with `def`, and send a result back with `return`.

```python
def add(a, b):
    return a + b

total = add(3, 4)
print(total)  # 7
```

**Why use functions?**
- Write the logic once, use it many times.
- Give a clear name to a piece of work.',3,1,2);
INSERT INTO "courses_lesson" VALUES(6,'Requests and Responses','When you open a website, two computers talk:

1. Your **browser** sends a **request** to a server.
2. The **server** sends back a **response**, usually an HTML page.
3. The browser reads the HTML, CSS and JavaScript and shows the page.

**Analogy:** the browser is a customer ordering at a counter,
and the server is the kitchen that prepares the order.',1,2,3);
INSERT INTO "courses_lesson" VALUES(7,'HTML: The Structure','**HTML** describes what is on a page, using **tags**.

```html
<h1>My First Page</h1>
<p>This is a paragraph.</p>
<a href="https://example.com">A link</a>
```

- `<h1>` is a main heading.
- `<p>` is a paragraph.
- `<a>` is a link.',1,2,4);
INSERT INTO "courses_lesson" VALUES(8,'CSS: The Style','**CSS** controls how a page looks: colors, fonts, spacing and layout.

```css
h1 {
  color: royalblue;
  font-size: 32px;
}

p {
  line-height: 1.6;
}
```

A CSS **rule** has a **selector** (`h1`) and **properties** (`color`, `font-size`).',2,2,4);
INSERT INTO "courses_lesson" VALUES(9,'JavaScript: The Behavior','**JavaScript** makes pages interactive: it reacts to clicks,
changes what is shown and talks to servers.

```javascript
const button = document.querySelector("button");

button.addEventListener("click", () => {
  alert("Thanks for clicking!");
});
```

Declare variables with `const` (can''t be reassigned) or `let` (can be).',3,2,4);
INSERT INTO "courses_lesson" VALUES(10,'What is Version Control?','**Version control** records the history of your files, so you can see
what changed, when, and go back if something breaks.

Without it, folders often end up like this:

```text
report.docx
report-final.docx
report-final-REAL.docx
```

**Git** is the most widely used version control tool. It runs on your computer.
**GitHub** is a website that stores Git projects online, so you can share them.

**Analogy:** Git is like save points in a game. You can always return to an earlier one.',1,3,5);
INSERT INTO "courses_lesson" VALUES(11,'Your First Commit','A **commit** is one saved version of your project, with a short message.

```bash
git init
git add .
git commit -m "Add home page"
```

1. `git init` turns the folder into a Git **repository**. You do this once.
2. `git add .` chooses which changes go into the next commit (`.` means all of them).
3. `git commit` saves them, with a message that says what changed.

**Tip:** write messages that finish the sentence "This commit will...",
such as *Add login form* or *Fix wrong total*.',2,3,5);
INSERT INTO "courses_lesson" VALUES(12,'Checking Status and History','These commands only **look** at your project, so they are always safe to run:

| Command | Shows |
|---|---|
| `git status` | Files that changed since the last commit |
| `git diff` | The exact lines that changed |
| `git log --oneline` | The list of commits, newest first |

Example of `git log --oneline`:

```text
a41c9e2 Fix wrong total
7be0d13 Add home page
```

The short code at the start is the commit''s **id**.',3,3,5);
INSERT INTO "courses_lesson" VALUES(13,'Branches','A **branch** is a separate line of work. You can try a new idea
without touching the version that already works.

```bash
git switch -c dark-theme
# ...edit files and commit...
git switch main
git merge dark-theme
```

- `git switch -c dark-theme` creates a branch and moves to it.
- `git switch main` goes back to the main branch.
- `git merge dark-theme` brings the finished work into `main`.',1,3,6);
INSERT INTO "courses_lesson" VALUES(14,'Push, Pull and Clone','A **remote** is a copy of your repository stored somewhere else, usually GitHub.

```bash
git clone https://github.com/example/project.git
git push
git pull
```

- `git clone` downloads a whole project for the first time.
- `git push` uploads your new commits.
- `git pull` downloads new commits made by others.

**Good habit:** pull before you start working, push when you finish.',2,3,6);
INSERT INTO "courses_lesson" VALUES(15,'Files You Should Not Commit','Some files should never go into a repository:

- **Secrets**, such as passwords and keys in a `.env` file.
- **Folders that can be rebuilt**, such as `node_modules/`.
- **Files made by your computer**, such as caches.

List them in a file named `.gitignore`:

```text
.env
node_modules/
__pycache__/
```

**Warning:** `.gitignore` only works for files that were never committed.
If a password was pushed, change the password, because it stays in the history.',3,3,6);
INSERT INTO "courses_lesson" VALUES(16,'Tables, Rows and Columns','A **database** stores data so that programs can find it quickly.
Most databases keep data in **tables**, which look like spreadsheets.

A table named `students`:

| id | name | city | score |
|---|---|---|---|
| 1 | Dara | Phnom Penh | 82 |
| 2 | Sokha | Siem Reap | 91 |
| 3 | Bopha | Battambang | 67 |

- Each **row** is one student.
- Each **column** is one fact about every student.
- The `id` is the **primary key**: a different value for every row.',1,4,7);
INSERT INTO "courses_lesson" VALUES(17,'SELECT: Asking Questions','**SQL** is the language for talking to a database.
`SELECT` reads data without changing it.

```sql
SELECT name, score
FROM students;
```

Result:

| name | score |
|---|---|
| Dara | 82 |
| Sokha | 91 |
| Bopha | 67 |

Use `*` to get every column:

```sql
SELECT * FROM students;
```',2,4,7);
INSERT INTO "courses_lesson" VALUES(18,'Filtering and Sorting','`WHERE` keeps only the rows that match a condition.
`ORDER BY` sorts the result.

```sql
SELECT name, score
FROM students
WHERE score >= 80
ORDER BY score DESC;
```

Result:

| name | score |
|---|---|
| Sokha | 91 |
| Dara | 82 |

- `DESC` means highest first. Without it, the lowest comes first.
- Combine conditions with `AND` and `OR`.
- Text goes in single quotes: `WHERE city = ''Siem Reap''`.',3,4,7);
INSERT INTO "courses_lesson" VALUES(19,'INSERT, UPDATE and DELETE','Three commands change the data in a table:

```sql
INSERT INTO students (name, city, score)
VALUES (''Vanna'', ''Kampot'', 75);

UPDATE students
SET score = 70
WHERE id = 3;

DELETE FROM students
WHERE id = 1;
```

**Warning:** always check the `WHERE` part. Without it,
`UPDATE` and `DELETE` affect **every row** in the table.

**Tip:** run a `SELECT` with the same `WHERE` first, to see which rows match.',1,4,8);
INSERT INTO "courses_lesson" VALUES(20,'Counting and Grouping','SQL can calculate for you:

```sql
SELECT COUNT(*) AS total, AVG(score) AS average
FROM students;
```

`GROUP BY` calculates once **for each group**, such as each city:

```sql
SELECT city, COUNT(*) AS students
FROM students
GROUP BY city;
```

Common functions: `COUNT`, `SUM`, `AVG`, `MIN` and `MAX`.

`AS` gives the result column a readable name.',2,4,8);
INSERT INTO "courses_lesson" VALUES(21,'Joining Two Tables','Good databases split data into several tables and **link** them,
so the same fact is never typed twice.

An `enrollments` table can point to a student by id:

| id | student_id | course |
|---|---|---|
| 1 | 1 | Biology |
| 2 | 2 | History |

`student_id` is a **foreign key**: it holds the `id` of a row in another table.
`JOIN` combines both tables:

```sql
SELECT students.name, enrollments.course
FROM enrollments
JOIN students ON students.id = enrollments.student_id;
```

Result: *Dara, Biology* and *Sokha, History*.',3,4,8);
INSERT INTO "courses_lesson" VALUES(22,'Starting with a Question','Data analysis means using data to **answer a question**.
A clear question tells you which data you need.

| Vague | Clear |
|---|---|
| Are sales good? | Did sales in June grow compared with May? |
| Do students like the course? | How many students finished the course? |

The usual steps:

1. **Ask** a clear question.
2. **Collect** the data.
3. **Clean** it.
4. **Analyze** it.
5. **Share** the answer.',1,5,9);
INSERT INTO "courses_lesson" VALUES(23,'Types of Data','The type of data decides what you can do with it.

- **Numerical** data is measured or counted: age, price, temperature.
- **Categorical** data puts things in groups: city, color, blood type.

You can average prices, but you can''t average cities. You can only **count** them.

**Watch out:** some numbers are really categories. A phone number is made
of digits, but an "average phone number" means nothing.',2,5,9);
INSERT INTO "courses_lesson" VALUES(24,'Cleaning Data','Real data is messy. Look at this small table:

| name | city | age |
|---|---|---|
| Dara | Phnom Penh | 20 |
| Dara | Phnom Penh | 20 |
| Sokha | phnom penh | |
| Bopha | Kampot | 210 |

It has four common problems:

- **Duplicates:** Dara appears twice.
- **Different spelling:** "Phnom Penh" and "phnom penh" would count as two cities.
- **Missing values:** Sokha has no age.
- **Impossible values:** nobody is 210 years old.

**Key point:** never guess a missing value silently. Leave it out or ask, and write down what you did.',3,5,9);
INSERT INTO "courses_lesson" VALUES(25,'Mean, Median and Mode','Three ways to describe a "typical" value:

- **Mean:** add everything and divide by how many there are.
- **Median:** the middle value after sorting.
- **Mode:** the value that appears most often.

```python
from statistics import mean, median, mode

salaries = [300, 300, 350, 400, 2650]

print(mean(salaries))    # 800
print(median(salaries))  # 350
print(mode(salaries))    # 300
```

One very large salary pulled the mean up to 800, although four of the five
people earn 400 or less. Here the **median** describes a typical person better.',1,5,10);
INSERT INTO "courses_lesson" VALUES(26,'Choosing the Right Chart','Choose a chart by what you want to show:

| To show | Use |
|---|---|
| Comparison between groups | Bar chart |
| Change over time | Line chart |
| Parts of a whole | Pie chart, with only a few slices |
| Relationship between two numbers | Scatter plot |

**Good chart habits:**
- Give it a title that says what it shows.
- Label the axes, with units.
- Start bar charts at zero, or small differences look huge.',2,5,10);
INSERT INTO "courses_lesson" VALUES(27,'Correlation Is Not Causation','Two things are **correlated** when they rise and fall together.
That doesn''t prove that one **causes** the other.

**Example:** ice cream sales and swimming accidents both rise in hot months.
Ice cream doesn''t cause accidents. The **hot weather** affects both.

Before saying "A causes B", ask:

1. Could something else cause both?
2. Could it be the other way around?
3. Could it be a coincidence?

Honest words help: write "is linked to" unless you have real proof of a cause.',3,5,10);
INSERT INTO "courses_lesson" VALUES(28,'What is UI Design?','**UI** (user interface) is everything a person sees and touches in an app:
buttons, text, pictures and menus.

**UX** (user experience) is how it feels to use the whole product.

**Analogy:** in a restaurant, the UI is the menu and the table setting.
The UX is the whole visit, including how long you waited.

A good interface is:
- **Clear:** people know what they can do.
- **Consistent:** the same things look and work the same way.
- **Forgiving:** mistakes are easy to undo.',1,6,11);
INSERT INTO "courses_lesson" VALUES(29,'Hierarchy and Spacing','**Visual hierarchy** shows people what to look at first. You create it with:

- **Size:** bigger things are seen first.
- **Weight and color:** bold or bright things stand out.
- **Position:** the top of a page gets more attention.

**White space** is the empty area around things. It isn''t wasted:
it groups related items and makes text easier to read.

**Rule of thumb:** put related things close together, and leave more space between groups.

```css
.card h2 { font-size: 24px; margin-bottom: 8px; }
.card p  { font-size: 16px; }
.card    { margin-bottom: 32px; }
```',2,6,11);
INSERT INTO "courses_lesson" VALUES(30,'Color and Contrast','Start with a **small** palette:

1. One **main** color for buttons and links.
2. A few **grays** for text, borders and backgrounds.
3. **Meaning** colors: green for success, red for errors.

**Contrast** is the difference between the text and its background.
Light gray text on white looks stylish but is hard to read.
The accessibility guideline WCAG asks for a contrast of at least **4.5 to 1** for normal text.

**Don''t rely on color alone.** Some people can''t tell red from green,
so add an icon or a word, such as "Error".',3,6,11);
INSERT INTO "courses_lesson" VALUES(31,'Buttons and Forms','**Buttons** should say what happens when you click them:

| Unclear | Clear |
|---|---|
| OK | Save changes |
| Submit | Create account |

Give each screen **one** main button, and make the others quieter.

**Forms** are easier when you:
- ask only for what you really need;
- keep a visible label above each field;
- show the error next to the field, and say how to fix it.

*"Password needs at least 8 characters"* helps. *"Invalid input"* doesn''t.',1,6,12);
INSERT INTO "courses_lesson" VALUES(32,'Designing for Phones','Many people will open your site on a phone. **Responsive design**
means one page that adapts to every screen size.

Designing for the small screen first is called **mobile first**.
It forces you to decide what matters most.

```css
.courses { display: grid; gap: 16px; }

@media (min-width: 768px) {
  .courses { grid-template-columns: 1fr 1fr 1fr; }
}
```

Here the courses are in one column on a phone, and three on wider screens.

**Remember fingers:** make buttons large enough to tap, about 44 pixels high,
with space between them.',2,6,12);
INSERT INTO "courses_lesson" VALUES(33,'Testing with Users','You know your own design too well to see its problems.
**User testing** means watching other people try it.

A simple test:

1. Choose a **task**, such as "Find a course and enroll in it".
2. Ask a person to do it while **thinking out loud**.
3. Watch and take notes. **Don''t help**, even when it''s hard to stay quiet.
4. Fix the biggest problem, then test again.

Even a few people will find many of the main problems.

**Key point:** when a person gets lost, the design is at fault, not the person.',3,6,12);
INSERT INTO "courses_lesson" VALUES(34,'Electrical Safety','- Electrical devices have certain power requirements.

- AC adapters are manufactured for specific laptops.
Exchanging AC adapters with a different type of laptop or device may cause damage to both the AC adapter and the laptop.

- Some printer parts, such as power supplies, contain high voltage. Check the printer manual for the location of high-voltage components.

![](/media/lessons/ITE8_Chp1.jpg)',1,7,13);
INSERT INTO "courses_lesson" VALUES(35,'ESD','- Electrostatic discharge (ESD) can occur when there is a buildup of an electric charge that exists on a surface which comes into contact with another differently charged surface.

- ESD can cause damage to computer equipment if not discharged properly.

- At least 3,000 volts of static electricity must build up before a person can feel ESD.

  - Follow these recommendations to help prevent ESD damage:

   - Keep all components in antistatic bags until you are ready to install them.

   - Use grounded mats on workbenches.

   - Use grounded floor mats in work areas.

   - Use antistatic wrist straps when working inside computers.

![](/media/lessons/ITE8_esd.jpg)',2,7,13);
INSERT INTO "courses_lesson" VALUES(36,'CPU','- The central processing unit (CPU) is responsible for interpreting and executing commands.

- The CPU is a small microchip that resides within a CPU package.

- The CPU socket is the connection between the motherboard and the processor.

- Modern CPU sockets and processor packages are built in following architectures:

- Pin Grid Array (PGA) - the pins are on the underside of the processor package and is inserted into the motherboard CPU socket.

- Land Grid Array (LGA) - the pins are in the socket instead of on the processor.

![](/media/lessons/ITE8_CPU_1.jpg)


![](/media/lessons/ITE8_CPU_2.jpg)',1,7,14);
INSERT INTO "courses_lesson" VALUES(37,'Motherboard','- The motherboard is the backbone of the computer.

- It is a printed circuit board (PCB) that contains buses, or electrical pathways, that interconnect electronic components.

- These components may be soldered directly to the motherboard, or added using sockets, expansion slots, and ports.


![](/media/lessons/ITE8_Motherboard.png)',2,7,14);
INSERT INTO "courses_lesson" VALUES(38,'Motherboard Components','- Major components on a motherboard include:

  - Central Processing Unit (CPU)
  - Random Access Memory (RAM)
  - Expansion slots
  - Chipset
  - Basic input/output system (BIOS) chip and Unified Extensible Firmware Interface (UEFI)          
  - chip
  - SATA connectors
  - Internal USB connector


![](/media/lessons/ITE8_Motherboard_Components.jpg)',3,7,14);
INSERT INTO "courses_lesson" VALUES(39,'Motherboard Chipsets','- Chipsetconsists of the integrated circuits on the motherboard that control how system hardware interacts with the CPU and motherboard.
- Most chipsets consist of the following two types:
  - Northbridge–Controls high speed access to the RAM and video card.
  - Southbridge–Allows the CPU to communicate with slower speed devices including hard drives, Universal Serial Bus (USB) ports, and expansion slots.


![](/media/lessons/ITE8_Motherboard_Chipset.jpg)',4,7,14);
INSERT INTO "courses_lesson" VALUES(40,'Motherboard Form Factor','The form factor of motherboards pertains to the size and shape of the board.

There are three common motherboard form factors: **Advanced Technology eXtended(ATX)**, **Micro-ATX**, and **ITX**.
The choice of motherboard form factor determines how individual components attach to it, the type of power supply required, and the shape of the computer case.

![](/media/lessons/ITE8_Motherboard_Form_Factors.jpg)',5,7,14);
INSERT INTO "courses_lesson" VALUES(41,'Memory','- **RAM** (Random Access Memory) is the computer''s short-term workspace. It holds the programs and files you are using right now.

- RAM is **volatile**: everything in it is lost when the power goes off. That is why you save your work to a drive.

- **ROM** (Read-Only Memory) is **non-volatile**: it keeps its contents without power. It holds the instructions the computer needs to start.

**Analogy:** RAM is your desk and the drive is your cupboard. A bigger desk lets you work on more things at once.

**RAM modules**

| Module | Used in |
|---|---|
| DIMM | Desktop computers |
| SO-DIMM (smaller) | Laptops |

- Each generation, such as **DDR4** and **DDR5**, has its notch in a different place, so the wrong type does not fit the slot. Check which type the motherboard supports before buying.

- Many motherboards run faster with two matching modules. This is called **dual channel**.

**Installing a module**

1. Turn off the computer, unplug it, and wear an antistatic wrist strap.
2. Open the clips on the memory slot.
3. Line up the notch with the slot.
4. Press down evenly until the clips close.',6,7,14);
INSERT INTO "courses_lesson" VALUES(42,'Cooling Systems','- Computer components produce heat while they work. Too much heat makes them slow down, shut off, or wear out sooner.

- A cooling system moves that heat away from the components and out of the case.

**Main parts**

| Part | What it does |
|---|---|
| Heat sink | Metal fins that draw heat away from a chip |
| CPU fan | Blows air through the heat sink |
| Case fans | Move cool air in and warm air out |
| Thermal paste | Fills tiny gaps between the CPU and the heat sink, so heat passes easily |

- **Air cooling** uses heat sinks and fans. It is simple and costs less.

- **Liquid cooling** pumps liquid past the hot parts to a radiator, where fans cool it. It suits very powerful computers.

**Good airflow:** a common setup pulls cool air in at the front and pushes warm air out at the back.

**Looking after it**

- Clean out dust regularly, because dust blocks airflow.
- Keep the vents clear. Do not push the case against a wall.
- Put on new thermal paste whenever you remove the CPU cooler.
- Never run the computer without the CPU cooler attached.',7,7,14);
INSERT INTO "courses_lesson" VALUES(43,'Case','- The **case** holds the parts of the computer and protects them from dust, bumps and spills.

- It also guides the airflow that keeps the parts cool.

**Common sizes**

| Case | Good for |
|---|---|
| Full tower | Many drives and large graphics cards |
| Mid tower | Most home and office computers |
| Mini tower or small form factor | Small desks and simple needs |

**Before choosing a case, check that:**

- it supports the **form factor** of your motherboard (ATX, Micro-ATX or ITX);
- the graphics card and the CPU cooler fit inside;
- it has enough places for drives and fans;
- it has the front ports you need, such as USB and audio.

A bigger case usually accepts smaller motherboards, but an ATX motherboard does not fit in an ITX case.

**Safety:** turn off the computer and unplug it before opening the case, and watch for sharp metal edges inside.',8,7,14);
INSERT INTO "courses_lesson" VALUES(44,'Power Supply','- The **power supply unit (PSU)** changes the **AC** power from the wall into the **DC** power that computer parts use.

- It provides three main voltages: **3.3 V**, **5 V** and **12 V**. The CPU and the graphics card take most of their power from 12 V.

**Common connectors**

| Connector | Powers |
|---|---|
| 24-pin ATX | The motherboard |
| 4-pin or 8-pin CPU | The processor |
| SATA power | Hard drives and SSDs |
| 6-pin or 8-pin PCIe | Graphics cards |

**Choosing the wattage**

1. Add up the power that all the parts need.
2. Choose a PSU with some room to spare.

For example, if the parts need about 400 W, a 550 W power supply leaves a safe margin and room for upgrades.

- An **80 PLUS** label means the PSU was tested for efficiency: less electricity is wasted as heat.

**Warning:** never open a power supply. It can hold a dangerous charge even after it is unplugged. If it fails, replace the whole unit.',9,7,14);
CREATE TABLE "courses_lessonimage" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "image" varchar(100) NOT NULL, "caption" varchar(200) NOT NULL, "uploaded_at" datetime NOT NULL, "lesson_id" bigint NOT NULL REFERENCES "courses_lesson" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "courses_lessonimage" VALUES(1,'lessons/ITE8_Chp1.jpg','','2026-12-28 17:32:55.882578',34);
INSERT INTO "courses_lessonimage" VALUES(2,'lessons/ITE8_esd.jpg','','2026-12-28 17:32:55.935761',35);
INSERT INTO "courses_lessonimage" VALUES(3,'lessons/ITE8_CPU_1.jpg','','2026-12-28 17:32:55.990129',36);
INSERT INTO "courses_lessonimage" VALUES(4,'lessons/ITE8_CPU_2.jpg','','2026-12-28 17:32:55.993232',36);
INSERT INTO "courses_lessonimage" VALUES(5,'lessons/ITE8_Motherboard.png','','2026-12-28 17:32:56.052863',37);
INSERT INTO "courses_lessonimage" VALUES(6,'lessons/ITE8_Motherboard_Components.jpg','','2026-12-28 17:32:56.109615',38);
INSERT INTO "courses_lessonimage" VALUES(7,'lessons/ITE8_Motherboard_Chipset.jpg','','2026-12-28 17:32:56.164634',39);
INSERT INTO "courses_lessonimage" VALUES(8,'lessons/ITE8_Motherboard_Form_Factors.jpg','','2026-12-28 17:32:56.216364',40);
CREATE TABLE "courses_lessonprogress" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "completed_at" datetime NOT NULL, "lesson_id" bigint NOT NULL REFERENCES "courses_lesson" ("id") DEFERRABLE INITIALLY DEFERRED, "student_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, CONSTRAINT "unique_lesson_progress" UNIQUE ("student_id", "lesson_id"));
CREATE TABLE "courses_question" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "text" varchar(500) NOT NULL, "quiz_id" bigint NOT NULL REFERENCES "courses_quiz" ("id") DEFERRABLE INITIALLY DEFERRED, "image" varchar(100) NOT NULL);
INSERT INTO "courses_question" VALUES(1,'Which function shows text on the screen?',1,'');
INSERT INTO "courses_question" VALUES(2,'What is Python best known for?',1,'');
INSERT INTO "courses_question" VALUES(3,'Which line stores the number 20 in a variable called age?',2,'');
INSERT INTO "courses_question" VALUES(4,'What type is the value "hello"?',2,'');
INSERT INTO "courses_question" VALUES(5,'How does Python show the code inside an if block?',3,'');
INSERT INTO "courses_question" VALUES(6,'Which keyword checks another condition after if?',3,'');
INSERT INTO "courses_question" VALUES(7,'Which loop runs once for each item in a list?',4,'');
INSERT INTO "courses_question" VALUES(8,'When does a while loop stop?',4,'');
INSERT INTO "courses_question" VALUES(9,'Which keyword defines a function?',5,'');
INSERT INTO "courses_question" VALUES(10,'What does return do?',5,'');
INSERT INTO "courses_question" VALUES(11,'What does a browser send to a server to get a page?',6,'');
INSERT INTO "courses_question" VALUES(12,'What does the server usually send back?',6,'');
INSERT INTO "courses_question" VALUES(13,'Which language describes the structure of a page?',7,'');
INSERT INTO "courses_question" VALUES(14,'Which tag makes a link?',7,'');
INSERT INTO "courses_question" VALUES(15,'Which language controls colors and spacing?',8,'');
INSERT INTO "courses_question" VALUES(16,'In the rule h1 { color: red; }, what is h1?',8,'');
INSERT INTO "courses_question" VALUES(17,'What is JavaScript mainly used for on a web page?',9,'');
INSERT INTO "courses_question" VALUES(18,'Which keyword declares a variable that cannot be reassigned?',9,'');
INSERT INTO "courses_question" VALUES(19,'What does version control record?',10,'');
INSERT INTO "courses_question" VALUES(20,'What is GitHub?',10,'');
INSERT INTO "courses_question" VALUES(21,'Where does Git itself run?',10,'');
INSERT INTO "courses_question" VALUES(22,'Which command turns a folder into a Git repository?',11,'');
INSERT INTO "courses_question" VALUES(23,'What does git add do?',11,'');
INSERT INTO "courses_question" VALUES(24,'Which is the most helpful commit message?',11,'');
INSERT INTO "courses_question" VALUES(25,'Which command lists the files that changed?',12,'');
INSERT INTO "courses_question" VALUES(26,'Which command shows past commits?',12,'');
INSERT INTO "courses_question" VALUES(27,'What does git diff show?',12,'');
INSERT INTO "courses_question" VALUES(28,'Why use a branch?',13,'');
INSERT INTO "courses_question" VALUES(29,'Which command brings a branch into the current one?',13,'');
INSERT INTO "courses_question" VALUES(30,'What does the -c in git switch -c do?',13,'');
INSERT INTO "courses_question" VALUES(31,'Which command uploads your commits?',14,'');
INSERT INTO "courses_question" VALUES(32,'Which command downloads a project for the first time?',14,'');
INSERT INTO "courses_question" VALUES(33,'What is a remote?',14,'');
INSERT INTO "courses_question" VALUES(34,'Which file lists what Git should skip?',15,'');
INSERT INTO "courses_question" VALUES(35,'Which file should never be committed?',15,'');
INSERT INTO "courses_question" VALUES(36,'A password was pushed to GitHub. What should you do?',15,'');
INSERT INTO "courses_question" VALUES(37,'What does one row in the students table hold?',16,'');
INSERT INTO "courses_question" VALUES(38,'What is special about a primary key?',16,'');
INSERT INTO "courses_question" VALUES(39,'In the table above, what is "city"?',16,'');
INSERT INTO "courses_question" VALUES(40,'Which keyword reads data from a table?',17,'');
INSERT INTO "courses_question" VALUES(41,'What does the * mean in SELECT *?',17,'');
INSERT INTO "courses_question" VALUES(42,'Which keyword names the table to read?',17,'');
INSERT INTO "courses_question" VALUES(43,'Which keyword keeps only matching rows?',18,'');
INSERT INTO "courses_question" VALUES(44,'What does ORDER BY score DESC do?',18,'');
INSERT INTO "courses_question" VALUES(45,'Which condition is written correctly?',18,'');
INSERT INTO "courses_question" VALUES(46,'Which command adds a new row?',19,'');
INSERT INTO "courses_question" VALUES(47,'What happens if you run DELETE without WHERE?',19,'');
INSERT INTO "courses_question" VALUES(48,'Which command changes an existing row?',19,'');
INSERT INTO "courses_question" VALUES(49,'Which function counts rows?',20,'');
INSERT INTO "courses_question" VALUES(50,'What does GROUP BY city do?',20,'');
INSERT INTO "courses_question" VALUES(51,'What does AVG(score) return?',20,'');
INSERT INTO "courses_question" VALUES(52,'What does a foreign key hold?',21,'');
INSERT INTO "courses_question" VALUES(53,'Which keyword combines two tables?',21,'');
INSERT INTO "courses_question" VALUES(54,'Why split data into linked tables?',21,'');
INSERT INTO "courses_question" VALUES(55,'What should come first in data analysis?',22,'');
INSERT INTO "courses_question" VALUES(56,'Which question is the clearest?',22,'');
INSERT INTO "courses_question" VALUES(57,'Which step comes right after collecting data?',22,'');
INSERT INTO "courses_question" VALUES(58,'Which one is numerical data?',23,'');
INSERT INTO "courses_question" VALUES(59,'Which one is categorical data?',23,'');
INSERT INTO "courses_question" VALUES(60,'Why should you not average phone numbers?',23,'');
INSERT INTO "courses_question" VALUES(61,'What is a duplicate?',24,'');
INSERT INTO "courses_question" VALUES(62,'An age of 210 is an example of what?',24,'');
INSERT INTO "courses_question" VALUES(63,'What should you do about a missing value?',24,'');
INSERT INTO "courses_question" VALUES(64,'What is the median?',25,'');
INSERT INTO "courses_question" VALUES(65,'What is the mean of 2, 4 and 6?',25,'');
INSERT INTO "courses_question" VALUES(66,'Which one is pulled up most by a single huge value?',25,'');
INSERT INTO "courses_question" VALUES(67,'Which chart best shows change over time?',26,'');
INSERT INTO "courses_question" VALUES(68,'Which chart best compares sales of five shops?',26,'');
INSERT INTO "courses_question" VALUES(69,'Why should a bar chart start at zero?',26,'');
INSERT INTO "courses_question" VALUES(70,'What does correlation mean?',27,'');
INSERT INTO "courses_question" VALUES(71,'Why do ice cream sales and swimming accidents rise together?',27,'');
INSERT INTO "courses_question" VALUES(72,'Which wording is safest without proof of a cause?',27,'');
INSERT INTO "courses_question" VALUES(73,'What does UI stand for?',28,'');
INSERT INTO "courses_question" VALUES(74,'Which one is part of the UI?',28,'');
INSERT INTO "courses_question" VALUES(75,'What does a consistent design mean?',28,'');
INSERT INTO "courses_question" VALUES(76,'What does visual hierarchy do?',29,'');
INSERT INTO "courses_question" VALUES(77,'What is white space for?',29,'');
INSERT INTO "courses_question" VALUES(78,'How should related items be placed?',29,'');
INSERT INTO "courses_question" VALUES(79,'What is contrast?',30,'');
INSERT INTO "courses_question" VALUES(80,'What is the WCAG minimum contrast for normal text?',30,'');
INSERT INTO "courses_question" VALUES(81,'Why add a word or icon to an error, not only red?',30,'');
INSERT INTO "courses_question" VALUES(82,'Which button label is the clearest?',31,'');
INSERT INTO "courses_question" VALUES(83,'Where should a form error appear?',31,'');
INSERT INTO "courses_question" VALUES(84,'How many main buttons should a screen usually have?',31,'');
INSERT INTO "courses_question" VALUES(85,'What does responsive design mean?',32,'');
INSERT INTO "courses_question" VALUES(86,'What does mobile first mean?',32,'');
INSERT INTO "courses_question" VALUES(87,'Why should buttons be large on a phone?',32,'');
INSERT INTO "courses_question" VALUES(88,'What should you do while a person tries your design?',33,'');
INSERT INTO "courses_question" VALUES(89,'Which is a good test task?',33,'');
INSERT INTO "courses_question" VALUES(90,'A tester gets lost. What does it mean?',33,'');
INSERT INTO "courses_question" VALUES(91,'What can happen if you use an AC adapter made for a different laptop?',34,'');
INSERT INTO "courses_question" VALUES(92,'Which printer part can contain high voltage?',34,'');
INSERT INTO "courses_question" VALUES(93,'Where can you find the location of high-voltage parts in a printer?',34,'');
INSERT INTO "courses_question" VALUES(94,'What does ESD stand for?',35,'');
INSERT INTO "courses_question" VALUES(95,'How much static electricity must build up before a person can feel ESD?',35,'');
INSERT INTO "courses_question" VALUES(96,'Where should you keep components until you install them?',35,'');
INSERT INTO "courses_question" VALUES(97,'What does the CPU do?',36,'');
INSERT INTO "courses_question" VALUES(98,'Where are the pins in a Land Grid Array (LGA) design?',36,'');
INSERT INTO "courses_question" VALUES(99,'What does the CPU socket connect?',36,'');
INSERT INTO "courses_question" VALUES(100,'What is the motherboard often called?',37,'');
INSERT INTO "courses_question" VALUES(101,'What are buses on a motherboard?',37,'');
INSERT INTO "courses_question" VALUES(102,'How can components be added to a motherboard without soldering?',37,'');
INSERT INTO "courses_question" VALUES(103,'Which of these is found on a motherboard?',38,'');
INSERT INTO "courses_question" VALUES(104,'What does BIOS stand for?',38,'');
INSERT INTO "courses_question" VALUES(105,'Which motherboard connector is used for drives?',38,'');
INSERT INTO "courses_question" VALUES(106,'What does a chipset control?',39,'');
INSERT INTO "courses_question" VALUES(107,'What does the Northbridge control?',39,'');
INSERT INTO "courses_question" VALUES(108,'Which part lets the CPU communicate with slower devices, such as USB ports?',39,'');
INSERT INTO "courses_question" VALUES(109,'What does the form factor of a motherboard describe?',40,'');
INSERT INTO "courses_question" VALUES(110,'Which of these is a motherboard form factor?',40,'');
INSERT INTO "courses_question" VALUES(111,'What does the form factor help decide?',40,'');
INSERT INTO "courses_question" VALUES(112,'What happens to the data in RAM when the power goes off?',41,'');
INSERT INTO "courses_question" VALUES(113,'Which memory module is used in most laptops?',41,'');
INSERT INTO "courses_question" VALUES(114,'Why does a DDR4 module not fit in a DDR5 slot?',41,'');
INSERT INTO "courses_question" VALUES(115,'What does thermal paste do?',42,'');
INSERT INTO "courses_question" VALUES(116,'Why should you clean dust out of a computer?',42,'');
INSERT INTO "courses_question" VALUES(117,'Where does liquid cooling release the heat?',42,'');
INSERT INTO "courses_question" VALUES(118,'What must a case support for the motherboard to fit?',43,'');
INSERT INTO "courses_question" VALUES(119,'Which case size suits most home and office computers?',43,'');
INSERT INTO "courses_question" VALUES(120,'What should you do before opening a case?',43,'');
INSERT INTO "courses_question" VALUES(121,'What does a power supply do?',44,'');
INSERT INTO "courses_question" VALUES(122,'Which connector powers the motherboard?',44,'');
INSERT INTO "courses_question" VALUES(123,'What should you do with a power supply that has failed?',44,'');
CREATE TABLE "courses_quiz" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "title" varchar(200) NOT NULL, "lesson_id" bigint NOT NULL UNIQUE REFERENCES "courses_lesson" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "courses_quiz" VALUES(1,'What is Python? Quiz',1);
INSERT INTO "courses_quiz" VALUES(2,'Variables and Types Quiz',2);
INSERT INTO "courses_quiz" VALUES(3,'Making Decisions Quiz',3);
INSERT INTO "courses_quiz" VALUES(4,'Loops Quiz',4);
INSERT INTO "courses_quiz" VALUES(5,'Functions Quiz',5);
INSERT INTO "courses_quiz" VALUES(6,'Requests and Responses Quiz',6);
INSERT INTO "courses_quiz" VALUES(7,'HTML Quiz',7);
INSERT INTO "courses_quiz" VALUES(8,'CSS Quiz',8);
INSERT INTO "courses_quiz" VALUES(9,'JavaScript Quiz',9);
INSERT INTO "courses_quiz" VALUES(10,'Version Control Quiz',10);
INSERT INTO "courses_quiz" VALUES(11,'First Commit Quiz',11);
INSERT INTO "courses_quiz" VALUES(12,'Status and History Quiz',12);
INSERT INTO "courses_quiz" VALUES(13,'Branches Quiz',13);
INSERT INTO "courses_quiz" VALUES(14,'Push, Pull and Clone Quiz',14);
INSERT INTO "courses_quiz" VALUES(15,'Gitignore Quiz',15);
INSERT INTO "courses_quiz" VALUES(16,'Tables Quiz',16);
INSERT INTO "courses_quiz" VALUES(17,'SELECT Quiz',17);
INSERT INTO "courses_quiz" VALUES(18,'Filtering and Sorting Quiz',18);
INSERT INTO "courses_quiz" VALUES(19,'Changing Data Quiz',19);
INSERT INTO "courses_quiz" VALUES(20,'Counting and Grouping Quiz',20);
INSERT INTO "courses_quiz" VALUES(21,'Joining Tables Quiz',21);
INSERT INTO "courses_quiz" VALUES(22,'Good Questions Quiz',22);
INSERT INTO "courses_quiz" VALUES(23,'Types of Data Quiz',23);
INSERT INTO "courses_quiz" VALUES(24,'Cleaning Data Quiz',24);
INSERT INTO "courses_quiz" VALUES(25,'Mean, Median and Mode Quiz',25);
INSERT INTO "courses_quiz" VALUES(26,'Charts Quiz',26);
INSERT INTO "courses_quiz" VALUES(27,'Correlation Quiz',27);
INSERT INTO "courses_quiz" VALUES(28,'UI Design Quiz',28);
INSERT INTO "courses_quiz" VALUES(29,'Hierarchy and Spacing Quiz',29);
INSERT INTO "courses_quiz" VALUES(30,'Color and Contrast Quiz',30);
INSERT INTO "courses_quiz" VALUES(31,'Buttons and Forms Quiz',31);
INSERT INTO "courses_quiz" VALUES(32,'Designing for Phones Quiz',32);
INSERT INTO "courses_quiz" VALUES(33,'User Testing Quiz',33);
INSERT INTO "courses_quiz" VALUES(34,'Electrical Safety Quiz',34);
INSERT INTO "courses_quiz" VALUES(35,'ESD Quiz',35);
INSERT INTO "courses_quiz" VALUES(36,'CPU Quiz',36);
INSERT INTO "courses_quiz" VALUES(37,'Motherboard Quiz',37);
INSERT INTO "courses_quiz" VALUES(38,'Motherboard Components Quiz',38);
INSERT INTO "courses_quiz" VALUES(39,'Motherboard Chipsets Quiz',39);
INSERT INTO "courses_quiz" VALUES(40,'Motherboard Form Factor Quiz',40);
INSERT INTO "courses_quiz" VALUES(41,'Memory Quiz',41);
INSERT INTO "courses_quiz" VALUES(42,'Cooling Systems Quiz',42);
INSERT INTO "courses_quiz" VALUES(43,'Case Quiz',43);
INSERT INTO "courses_quiz" VALUES(44,'Power Supply Quiz',44);
CREATE TABLE "courses_unit" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "title" varchar(200) NOT NULL, "order" integer unsigned NOT NULL CHECK ("order" >= 0), "course_id" bigint NOT NULL REFERENCES "courses_course" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "courses_unit" VALUES(1,'Getting Started',1,1);
INSERT INTO "courses_unit" VALUES(2,'Control Flow',2,1);
INSERT INTO "courses_unit" VALUES(3,'How the Web Works',1,2);
INSERT INTO "courses_unit" VALUES(4,'The Three Languages',2,2);
INSERT INTO "courses_unit" VALUES(5,'Saving Your Work',1,3);
INSERT INTO "courses_unit" VALUES(6,'Working with Others',2,3);
INSERT INTO "courses_unit" VALUES(7,'Reading Data',1,4);
INSERT INTO "courses_unit" VALUES(8,'Changing and Combining Data',2,4);
INSERT INTO "courses_unit" VALUES(9,'Preparing Data',1,5);
INSERT INTO "courses_unit" VALUES(10,'Finding and Sharing Answers',2,5);
INSERT INTO "courses_unit" VALUES(11,'Visual Foundations',1,6);
INSERT INTO "courses_unit" VALUES(12,'Designing for People',2,6);
INSERT INTO "courses_unit" VALUES(13,'Personal Computer',1,7);
INSERT INTO "courses_unit" VALUES(14,'PC Components',2,7);
CREATE TABLE "django_admin_log" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "object_id" text NULL, "object_repr" varchar(200) NOT NULL, "action_flag" smallint unsigned NOT NULL CHECK ("action_flag" >= 0), "change_message" text NOT NULL, "content_type_id" integer NULL REFERENCES "django_content_type" ("id") DEFERRABLE INITIALLY DEFERRED, "user_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "action_time" datetime NOT NULL);
CREATE TABLE "django_content_type" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "app_label" varchar(100) NOT NULL, "model" varchar(100) NOT NULL);
INSERT INTO "django_content_type" VALUES(1,'admin','logentry');
INSERT INTO "django_content_type" VALUES(2,'auth','group');
INSERT INTO "django_content_type" VALUES(3,'auth','permission');
INSERT INTO "django_content_type" VALUES(4,'auth','user');
INSERT INTO "django_content_type" VALUES(5,'contenttypes','contenttype');
INSERT INTO "django_content_type" VALUES(6,'sessions','session');
INSERT INTO "django_content_type" VALUES(7,'courses','adminaction');
INSERT INTO "django_content_type" VALUES(8,'courses','attempt');
INSERT INTO "django_content_type" VALUES(9,'courses','category');
INSERT INTO "django_content_type" VALUES(10,'courses','choice');
INSERT INTO "django_content_type" VALUES(11,'courses','course');
INSERT INTO "django_content_type" VALUES(12,'courses','enrollment');
INSERT INTO "django_content_type" VALUES(13,'courses','lesson');
INSERT INTO "django_content_type" VALUES(14,'courses','lessonimage');
INSERT INTO "django_content_type" VALUES(15,'courses','lessonprogress');
INSERT INTO "django_content_type" VALUES(16,'courses','question');
INSERT INTO "django_content_type" VALUES(17,'courses','quiz');
INSERT INTO "django_content_type" VALUES(18,'courses','unit');
CREATE TABLE "django_migrations" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "app" varchar(255) NOT NULL, "name" varchar(255) NOT NULL, "applied" datetime NOT NULL);
INSERT INTO "django_migrations" VALUES(1,'contenttypes','0001_initial','2026-12-28 17:32:51.586844');
INSERT INTO "django_migrations" VALUES(2,'auth','0001_initial','2026-12-28 17:32:51.601427');
INSERT INTO "django_migrations" VALUES(3,'admin','0001_initial','2026-12-28 17:32:51.611671');
INSERT INTO "django_migrations" VALUES(4,'admin','0002_logentry_remove_auto_add','2026-12-28 17:32:51.622775');
INSERT INTO "django_migrations" VALUES(5,'admin','0003_logentry_add_action_flag_choices','2026-12-28 17:32:51.630472');
INSERT INTO "django_migrations" VALUES(6,'contenttypes','0002_remove_content_type_name','2026-12-28 17:32:51.650001');
INSERT INTO "django_migrations" VALUES(7,'auth','0002_alter_permission_name_max_length','2026-12-28 17:32:51.659324');
INSERT INTO "django_migrations" VALUES(8,'auth','0003_alter_user_email_max_length','2026-12-28 17:32:51.683768');
INSERT INTO "django_migrations" VALUES(9,'auth','0004_alter_user_username_opts','2026-12-28 17:32:51.690640');
INSERT INTO "django_migrations" VALUES(10,'auth','0005_alter_user_last_login_null','2026-12-28 17:32:51.702028');
INSERT INTO "django_migrations" VALUES(11,'auth','0006_require_contenttypes_0002','2026-12-28 17:32:51.705107');
INSERT INTO "django_migrations" VALUES(12,'auth','0007_alter_validators_add_error_messages','2026-12-28 17:32:51.712483');
INSERT INTO "django_migrations" VALUES(13,'auth','0008_alter_user_username_max_length','2026-12-28 17:32:51.722562');
INSERT INTO "django_migrations" VALUES(14,'auth','0009_alter_user_last_name_max_length','2026-12-28 17:32:51.732309');
INSERT INTO "django_migrations" VALUES(15,'auth','0010_alter_group_name_max_length','2026-12-28 17:32:51.741453');
INSERT INTO "django_migrations" VALUES(16,'auth','0011_update_proxy_permissions','2026-12-28 17:32:51.748078');
INSERT INTO "django_migrations" VALUES(17,'auth','0012_alter_user_first_name_max_length','2026-12-28 17:32:51.758369');
INSERT INTO "django_migrations" VALUES(18,'courses','0001_initial','2026-12-28 17:32:51.824997');
INSERT INTO "django_migrations" VALUES(19,'courses','0002_images','2026-12-28 17:32:51.855471');
INSERT INTO "django_migrations" VALUES(20,'courses','0003_course_review_and_admin_log','2026-12-28 17:32:51.921996');
INSERT INTO "django_migrations" VALUES(21,'sessions','0001_initial','2026-12-28 17:32:51.930356');
CREATE TABLE "django_session" ("session_key" varchar(40) NOT NULL PRIMARY KEY, "session_data" text NOT NULL, "expire_date" datetime NOT NULL);
CREATE UNIQUE INDEX "auth_group_permissions_group_id_permission_id_0cd325b0_uniq" ON "auth_group_permissions" ("group_id", "permission_id");
CREATE INDEX "auth_group_permissions_group_id_b120cbf9" ON "auth_group_permissions" ("group_id");
CREATE INDEX "auth_group_permissions_permission_id_84c5c92e" ON "auth_group_permissions" ("permission_id");
CREATE UNIQUE INDEX "auth_user_groups_user_id_group_id_94350c0c_uniq" ON "auth_user_groups" ("user_id", "group_id");
CREATE INDEX "auth_user_groups_user_id_6a12ed8b" ON "auth_user_groups" ("user_id");
CREATE INDEX "auth_user_groups_group_id_97559544" ON "auth_user_groups" ("group_id");
CREATE UNIQUE INDEX "auth_user_user_permissions_user_id_permission_id_14a6b632_uniq" ON "auth_user_user_permissions" ("user_id", "permission_id");
CREATE INDEX "auth_user_user_permissions_user_id_a95ead1b" ON "auth_user_user_permissions" ("user_id");
CREATE INDEX "auth_user_user_permissions_permission_id_1fbb5f2c" ON "auth_user_user_permissions" ("permission_id");
CREATE INDEX "django_admin_log_content_type_id_c4bce8eb" ON "django_admin_log" ("content_type_id");
CREATE INDEX "django_admin_log_user_id_c564eba6" ON "django_admin_log" ("user_id");
CREATE UNIQUE INDEX "django_content_type_app_label_model_76bd3d3b_uniq" ON "django_content_type" ("app_label", "model");
CREATE UNIQUE INDEX "auth_permission_content_type_id_codename_01ab375a_uniq" ON "auth_permission" ("content_type_id", "codename");
CREATE INDEX "auth_permission_content_type_id_2f476e4b" ON "auth_permission" ("content_type_id");
CREATE INDEX "courses_lesson_course_id_16bc4882" ON "courses_lesson" ("course_id");
CREATE INDEX "courses_choice_question_id_e3bc6751" ON "courses_choice" ("question_id");
CREATE INDEX "courses_attempt_student_id_7775be2a" ON "courses_attempt" ("student_id");
CREATE INDEX "courses_attempt_quiz_id_e64d5485" ON "courses_attempt" ("quiz_id");
CREATE INDEX "courses_unit_course_id_d0ab1c2d" ON "courses_unit" ("course_id");
CREATE INDEX "courses_lesson_unit_id_95757a9b" ON "courses_lesson" ("unit_id");
CREATE INDEX "courses_enrollment_course_id_2631503e" ON "courses_enrollment" ("course_id");
CREATE INDEX "courses_enrollment_student_id_aebf8536" ON "courses_enrollment" ("student_id");
CREATE INDEX "courses_lessonprogress_lesson_id_b0b36960" ON "courses_lessonprogress" ("lesson_id");
CREATE INDEX "courses_lessonprogress_student_id_ec3bfdc8" ON "courses_lessonprogress" ("student_id");
CREATE INDEX "courses_question_quiz_id_7bd87b34" ON "courses_question" ("quiz_id");
CREATE INDEX "courses_lessonimage_lesson_id_2fa28950" ON "courses_lessonimage" ("lesson_id");
CREATE INDEX "courses_course_category_id_d64b93bf" ON "courses_course" ("category_id");
CREATE INDEX "courses_course_instructor_id_5b0643dc" ON "courses_course" ("instructor_id");
CREATE INDEX "courses_adminaction_actor_id_01803247" ON "courses_adminaction" ("actor_id");
CREATE INDEX "django_session_expire_date_a5c62663" ON "django_session" ("expire_date");
DELETE FROM "sqlite_sequence";
INSERT INTO "sqlite_sequence" VALUES('django_migrations',21);
INSERT INTO "sqlite_sequence" VALUES('django_admin_log',0);
INSERT INTO "sqlite_sequence" VALUES('django_content_type',18);
INSERT INTO "sqlite_sequence" VALUES('auth_permission',72);
INSERT INTO "sqlite_sequence" VALUES('auth_group',2);
INSERT INTO "sqlite_sequence" VALUES('auth_user',2);
INSERT INTO "sqlite_sequence" VALUES('courses_question',123);
INSERT INTO "sqlite_sequence" VALUES('courses_course',7);
INSERT INTO "sqlite_sequence" VALUES('auth_group_permissions',31);
INSERT INTO "sqlite_sequence" VALUES('auth_user_groups',2);
INSERT INTO "sqlite_sequence" VALUES('courses_category',5);
INSERT INTO "sqlite_sequence" VALUES('courses_unit',14);
INSERT INTO "sqlite_sequence" VALUES('courses_lesson',44);
INSERT INTO "sqlite_sequence" VALUES('courses_quiz',44);
INSERT INTO "sqlite_sequence" VALUES('courses_choice',369);
INSERT INTO "sqlite_sequence" VALUES('courses_lessonimage',8);
COMMIT;
