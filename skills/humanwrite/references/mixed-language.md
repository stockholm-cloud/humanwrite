# Mixed Russian and English

Identify which spans are editable prose. Keep embedded terminology, product names, exact UI labels, citations, and code in their original form unless the user requests changes. Apply each language's conventions to its own editable passage and preserve the language boundaries and layout. An attributed English sentence inside Russian prose belongs to the source quoted by the author. Work around it in Russian.

In technical prose, preserve case, punctuation, and spelling inside identifiers, shell commands, flags, paths, URLs, and code. Adjust the surrounding syntax where an imported term is hard to inflect. Preserve a documented distinction between similar terms.

Keep bilingual labels aligned with their corresponding passages, even when one version uses a shorter idiomatic formulation. When a UI label and a prose description differ, preserve the UI label exactly and edit the prose. Leave existing paired translations in their own languages. Flag a meaningful conflict between the versions when the task calls for comparing them.

Synthetic example: «При использовании параметра `--dry-run` осуществляется только вывод списка изменений» → «С параметром `--dry-run` команда только выводит список изменений». Preserve the restriction expressed by «только».
