# SwiftUI ingestion

## Discovery

Resolve all JSON paths from the content repository root. A GitHub raw file base uses https://raw.githubusercontent.com/OWNER/REPO/COMMIT/ for a public repository. Resolve a release tag or branch to an immutable commit before loading files so the catalog and packages agree. For a private repository use a controlled delivery service or user-scoped authorization. Never embed a personal token in an app.

Use URLSession, Codable and an actor for synchronization. Reject unsupported major schema versions. Parse lastUpdated as ISO 8601 with fractional seconds. Load catalog.json, disciplines.json and paths.json once per release, using conditional HTTP requests where supported. Cache course metadata by id. Compare sha256 with the installed catalog to identify changed packages. A new catalog version can also change reading lists without changing any course. Fetch only selected new or changed packages.

## Verification

1. Fetch fileIndex, a JSON array of path, bytes and lowercase hex sha256. Reject repeated, absolute or traversing paths. Sort by ascending UTF-8 path bytes. All package paths here are ASCII.
2. For each record concatenate its 64-character lowercase hex digest, two ASCII spaces, its root-relative path and one LF. Hash the concatenated UTF-8 bytes using CryptoKit SHA256 and compare the lowercase hex result with the catalog sha256. This covers file contents and paths, including course.json, local sources, quizzes, lessons and referenced assets. The inventory itself is excluded to avoid self-reference.
3. Verify each downloaded file against the inventory using raw bytes before parsing. downloadBytes includes the inventory and each payload once per package before transport compression. It excludes root catalogs. Deduplicate cached assets by hash. Hash checks detect changes relative to a trusted catalog. Use trusted release delivery.
4. Stage verified files under Application Support and atomically replace the installed version only after all checks succeed. Keep the previous copy on failure.

## Rendering

Use kind to distinguish course, short-course and briefing. Display completeness separately from publicationStatus. Null cover and difficulty are intentional. Use an app-native fallback when cover is null. For eight-chapter material follow chapters[].lessonIds. Otherwise show lessons in array order. Short courses start with the primary lesson and then three connection lessons. These are copied readings. Render disciplineGuide once as optional context. Related courses, individual lesson links and path steps use IDs.

Render Markdown with a CommonMark-capable reader. Resolve Markdown images relative to the lesson. Use sources.json by lessonId. Chapter six includes a weekly-fleet widget. Bind a day slider to minDays through maxDays, initialize defaultDays and calculate (days + 6) / 7 with positive integer arithmetic. Treat formula as documentation only. Do not evaluate arbitrary code. Empty quiz arrays mean no quiz UI.

Keep bookmarks, notes and completion in a separate local or user-specific store keyed by permanent IDs. Course progress for the original eight chapters is distinct from the 333 short topics. Original routes are optional provenance, never primary keys. Count a connected reading as a separate completion only if the user explicitly marks that course read.

## Catalog 1.3.0

Each Markdown lesson ends with a Resources heading. Preserve its attribution, license and revision links, including when reading offline. Render related-course navigation after the reading. If also rendering sources.json, deduplicate by URL so a reference already visible in Markdown appears once. Resolve PNG images relative to the lesson file using the verified course inventory. Course and discipline counts are variable. The new packages have no original site route. Use the catalog manifest paths and stable IDs. Reading paths remain optional and the Python example is a repository companion outside the iOS download.
