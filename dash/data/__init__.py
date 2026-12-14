from gino import Gino
from sqlalchemy.dialects import registry

# SQLAlchemy 1.3 finds gino's dialect through pkg_resources entry points, and
# pkg_resources is gone from modern setuptools.
registry.register('postgresql.asyncpg', 'gino.dialects.asyncpg', 'AsyncpgDialect')
registry.register('asyncpg', 'gino.dialects.asyncpg', 'AsyncpgDialect')

db = Gino()
