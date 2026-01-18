# db/redshift_dialect.py

from sqlalchemy.dialects import registry
from sqlalchemy.dialects.postgresql.psycopg2 import PGDialect_psycopg2


class RedshiftPostgresDialect(PGDialect_psycopg2):
    """PostgreSQL dialect tweaked for Amazon Redshift."""

    def _set_backslash_escapes(self, connection):
        """
        Override SQLAlchemy's default logic, which does:

            SHOW standard_conforming_strings;

        Redshift does not support this parameter and raises
        'unrecognized configuration parameter "standard_conforming_strings"'.

        We simply hard-code the behaviour instead of probing.
        """
        # Equivalent of "standard_conforming_strings = on"
        # i.e. backslash escapes are NOT special
        self._backslash_escapes = False


# Register the dialect under a custom name.
# After this, URLs starting with "redshift_custom://" will use this dialect.
registry.register("redshift_custom", __name__, "RedshiftPostgresDialect")
