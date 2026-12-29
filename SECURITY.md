# Security

For a sensitive issue, use private vulnerability reporting on the repository's Security tab if enabled, or contact a maintainer privately. Include the version, impact and a minimal synthetic reproduction. Keep sensitive details out of public issues.

Review the skill and scripts before allowing command execution. Treat stories as untrusted input. Use sanitized data approved for your agent environment. Generated packs may contain confidential requirements. Inspect them before sharing.

The workbook builder writes free text as literal cells. When reviewing raw CSVs, import fields as text and disable formula interpretation. Open only trusted workbooks. Run the builder on dedicated local pack folders, since a successful refresh replaces the matching workbook.
