-- LearnOnline database schema (SQLite): tables and indexes, no data.

CREATE TABLE "auth_group" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "name" varchar(150) NOT NULL UNIQUE
);

CREATE TABLE "auth_group_permissions" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "group_id" integer NOT NULL REFERENCES "auth_group" ("id") DEFERRABLE INITIALLY DEFERRED,
    "permission_id" integer NOT NULL REFERENCES "auth_permission" ("id") DEFERRABLE INITIALLY DEFERRED
);

CREATE TABLE "auth_permission" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "content_type_id" integer NOT NULL REFERENCES "django_content_type" ("id") DEFERRABLE INITIALLY DEFERRED,
    "codename" varchar(100) NOT NULL,
    "name" varchar(255) NOT NULL
);

CREATE TABLE "auth_user" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "password" varchar(128) NOT NULL,
    "last_login" datetime NULL,
    "is_superuser" bool NOT NULL,
    "username" varchar(150) NOT NULL UNIQUE,
    "last_name" varchar(150) NOT NULL,
    "email" varchar(254) NOT NULL,
    "is_staff" bool NOT NULL,
    "is_active" bool NOT NULL,
    "date_joined" datetime NOT NULL,
    "first_name" varchar(150) NOT NULL
);

CREATE TABLE "auth_user_groups" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "user_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED,
    "group_id" integer NOT NULL REFERENCES "auth_group" ("id") DEFERRABLE INITIALLY DEFERRED
);

CREATE TABLE "auth_user_user_permissions" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "user_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED,
    "permission_id" integer NOT NULL REFERENCES "auth_permission" ("id") DEFERRABLE INITIALLY DEFERRED
);

CREATE TABLE "courses_adminaction" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "action" varchar(200) NOT NULL,
    "target" varchar(200) NOT NULL,
    "created_at" datetime NOT NULL,
    "actor_id" integer NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED
);

CREATE TABLE "courses_attempt" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "score" integer unsigned NOT NULL CHECK ("score" >= 0),
    "total" integer unsigned NOT NULL CHECK ("total" >= 0),
    "taken_at" datetime NOT NULL,
    "student_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED,
    "quiz_id" bigint NOT NULL REFERENCES "courses_quiz" ("id") DEFERRABLE INITIALLY DEFERRED
);

CREATE TABLE "courses_category" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "name" varchar(100) NOT NULL UNIQUE
);

CREATE TABLE "courses_choice" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "text" varchar(200) NOT NULL,
    "is_correct" bool NOT NULL,
    "question_id" bigint NOT NULL REFERENCES "courses_question" ("id") DEFERRABLE INITIALLY DEFERRED
);

CREATE TABLE "courses_course" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "title" varchar(200) NOT NULL,
    "description" text NOT NULL,
    "created_at" datetime NOT NULL,
    "category_id" bigint NOT NULL REFERENCES "courses_category" ("id") DEFERRABLE INITIALLY DEFERRED,
    "instructor_id" integer NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED,
    "cover_image" varchar(100) NOT NULL,
    "status" varchar(10) NOT NULL,
    "review_note" text NOT NULL,
    "submitted_at" datetime NULL,
    "is_featured" bool NOT NULL
);

CREATE TABLE "courses_enrollment" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "enrolled_at" datetime NOT NULL,
    "course_id" bigint NOT NULL REFERENCES "courses_course" ("id") DEFERRABLE INITIALLY DEFERRED,
    "student_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED,
    CONSTRAINT "unique_enrollment" UNIQUE ("student_id", "course_id")
);

CREATE TABLE "courses_lesson" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "title" varchar(200) NOT NULL,
    "content" text NOT NULL,
    "order" integer unsigned NOT NULL CHECK ("order" >= 0),
    "course_id" bigint NOT NULL REFERENCES "courses_course" ("id") DEFERRABLE INITIALLY DEFERRED,
    "unit_id" bigint NULL REFERENCES "courses_unit" ("id") DEFERRABLE INITIALLY DEFERRED
);

CREATE TABLE "courses_lessonimage" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "image" varchar(100) NOT NULL,
    "caption" varchar(200) NOT NULL,
    "uploaded_at" datetime NOT NULL,
    "lesson_id" bigint NOT NULL REFERENCES "courses_lesson" ("id") DEFERRABLE INITIALLY DEFERRED
);

CREATE TABLE "courses_lessonprogress" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "completed_at" datetime NOT NULL,
    "lesson_id" bigint NOT NULL REFERENCES "courses_lesson" ("id") DEFERRABLE INITIALLY DEFERRED,
    "student_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED,
    CONSTRAINT "unique_lesson_progress" UNIQUE ("student_id", "lesson_id")
);

CREATE TABLE "courses_question" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "text" varchar(500) NOT NULL,
    "quiz_id" bigint NOT NULL REFERENCES "courses_quiz" ("id") DEFERRABLE INITIALLY DEFERRED,
    "image" varchar(100) NOT NULL
);

CREATE TABLE "courses_quiz" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "title" varchar(200) NOT NULL,
    "lesson_id" bigint NOT NULL UNIQUE REFERENCES "courses_lesson" ("id") DEFERRABLE INITIALLY DEFERRED
);

CREATE TABLE "courses_unit" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "title" varchar(200) NOT NULL,
    "order" integer unsigned NOT NULL CHECK ("order" >= 0),
    "course_id" bigint NOT NULL REFERENCES "courses_course" ("id") DEFERRABLE INITIALLY DEFERRED
);

CREATE TABLE "django_admin_log" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "object_id" text NULL,
    "object_repr" varchar(200) NOT NULL,
    "action_flag" smallint unsigned NOT NULL CHECK ("action_flag" >= 0),
    "change_message" text NOT NULL,
    "content_type_id" integer NULL REFERENCES "django_content_type" ("id") DEFERRABLE INITIALLY DEFERRED,
    "user_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED,
    "action_time" datetime NOT NULL
);

CREATE TABLE "django_content_type" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "app_label" varchar(100) NOT NULL,
    "model" varchar(100) NOT NULL
);

CREATE TABLE "django_migrations" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "app" varchar(255) NOT NULL,
    "name" varchar(255) NOT NULL,
    "applied" datetime NOT NULL
);

CREATE TABLE "django_session" (
    "session_key" varchar(40) NOT NULL PRIMARY KEY,
    "session_data" text NOT NULL,
    "expire_date" datetime NOT NULL
);

CREATE INDEX "auth_group_permissions_group_id_b120cbf9" ON "auth_group_permissions" ("group_id");

CREATE UNIQUE INDEX "auth_group_permissions_group_id_permission_id_0cd325b0_uniq" ON "auth_group_permissions" ("group_id", "permission_id");

CREATE INDEX "auth_group_permissions_permission_id_84c5c92e" ON "auth_group_permissions" ("permission_id");

CREATE INDEX "auth_permission_content_type_id_2f476e4b" ON "auth_permission" ("content_type_id");

CREATE UNIQUE INDEX "auth_permission_content_type_id_codename_01ab375a_uniq" ON "auth_permission" ("content_type_id", "codename");

CREATE INDEX "auth_user_groups_group_id_97559544" ON "auth_user_groups" ("group_id");

CREATE INDEX "auth_user_groups_user_id_6a12ed8b" ON "auth_user_groups" ("user_id");

CREATE UNIQUE INDEX "auth_user_groups_user_id_group_id_94350c0c_uniq" ON "auth_user_groups" ("user_id", "group_id");

CREATE INDEX "auth_user_user_permissions_permission_id_1fbb5f2c" ON "auth_user_user_permissions" ("permission_id");

CREATE INDEX "auth_user_user_permissions_user_id_a95ead1b" ON "auth_user_user_permissions" ("user_id");

CREATE UNIQUE INDEX "auth_user_user_permissions_user_id_permission_id_14a6b632_uniq" ON "auth_user_user_permissions" ("user_id", "permission_id");

CREATE INDEX "courses_adminaction_actor_id_01803247" ON "courses_adminaction" ("actor_id");

CREATE INDEX "courses_attempt_quiz_id_e64d5485" ON "courses_attempt" ("quiz_id");

CREATE INDEX "courses_attempt_student_id_7775be2a" ON "courses_attempt" ("student_id");

CREATE INDEX "courses_choice_question_id_e3bc6751" ON "courses_choice" ("question_id");

CREATE INDEX "courses_course_category_id_d64b93bf" ON "courses_course" ("category_id");

CREATE INDEX "courses_course_instructor_id_5b0643dc" ON "courses_course" ("instructor_id");

CREATE INDEX "courses_enrollment_course_id_2631503e" ON "courses_enrollment" ("course_id");

CREATE INDEX "courses_enrollment_student_id_aebf8536" ON "courses_enrollment" ("student_id");

CREATE INDEX "courses_lesson_course_id_16bc4882" ON "courses_lesson" ("course_id");

CREATE INDEX "courses_lesson_unit_id_95757a9b" ON "courses_lesson" ("unit_id");

CREATE INDEX "courses_lessonimage_lesson_id_2fa28950" ON "courses_lessonimage" ("lesson_id");

CREATE INDEX "courses_lessonprogress_lesson_id_b0b36960" ON "courses_lessonprogress" ("lesson_id");

CREATE INDEX "courses_lessonprogress_student_id_ec3bfdc8" ON "courses_lessonprogress" ("student_id");

CREATE INDEX "courses_question_quiz_id_7bd87b34" ON "courses_question" ("quiz_id");

CREATE INDEX "courses_unit_course_id_d0ab1c2d" ON "courses_unit" ("course_id");

CREATE INDEX "django_admin_log_content_type_id_c4bce8eb" ON "django_admin_log" ("content_type_id");

CREATE INDEX "django_admin_log_user_id_c564eba6" ON "django_admin_log" ("user_id");

CREATE UNIQUE INDEX "django_content_type_app_label_model_76bd3d3b_uniq" ON "django_content_type" ("app_label", "model");

CREATE INDEX "django_session_expire_date_a5c62663" ON "django_session" ("expire_date");
