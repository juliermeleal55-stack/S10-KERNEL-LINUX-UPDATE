# Development scripts

Scripts will be added only when there is a concrete repeatable task.

Planned checks:
- verify repository/device metadata;
- report source manifest and commit revisions;
- check patch formatting and whitespace;
- validate DTS syntax using the tools from the selected kernel tree;
- collect build logs and test metadata.

Do not add scripts that silently modify source or device partitions. Every script must document its inputs, outputs and side effects.
