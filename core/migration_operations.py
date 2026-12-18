from django.db import migrations


class CreateModelIfMissing(migrations.CreateModel):
    def database_forwards(self, app_label, schema_editor, from_state, to_state):
        model = to_state.apps.get_model(app_label, self.name)
        existing_tables = schema_editor.connection.introspection.table_names()

        if model._meta.db_table not in existing_tables:
            super().database_forwards(
                app_label,
                schema_editor,
                from_state,
                to_state,
            )

    def database_backwards(self, app_label, schema_editor, from_state, to_state):
        # Baseline tables may predate migrations; reversing must not delete user data.
        pass
