import argparse
import pandas as pd
from db.db import get_db_hook
from utilities import utils
from sqlalchemy.exc import IntegrityError

def main(args):
    """Main function."""
    config = utils.load_json_file(args.config)
    print(config)

    connection, factory = get_db_hook(
        config=config.get("database"),
        create=True,
        # logger: Optional[logging.Logger] = None
    )
    from db.models import students01, material01
    existing = factory.session.query(students01).filter_by(

    ).first()

    if not existing:
        s1 = students01(std_no=10, std_name="Alaa", std_age=35)
        factory.add(s1, commit=True)

    else:
        print("Record already exists — skipping insert.")

    # df = connection.select("select * from jaf.std mm ;")
    # df = connection.insert("select * from public.std mm ;")
    result = connection.execute("select * from jaf.std mm ;")
    df = pd.DataFrame(result.fetchall(), columns=result.keys())
    print(df)
    existing = factory.session.query(material01).filter_by(

    ).first()

    if not existing:
        s2 = material01(mtl_no=1, mtl_name="CS", mtl_std_no=10, mtl_std_mark=35)
        factory.add(s2, commit=True)
    else:
        print("Record already exists — skipping insert.")

    # df = connection.select("select * from jaf.std mm ;")
    # df = connection.insert("select * from public.std mm ;")
    result = connection.execute("select * from jaf.material mm ;")
    df = pd.DataFrame(result.fetchall(), columns=result.keys())
    print(df)
    # print(df.info())
    # print(df.describe())

    connection.close(), factory.close()



def cli():
    parser = argparse.ArgumentParser()
    parser.add_argument('-c', "--config",
                        default="config/configs.json", help="Path to config file")
    args = parser.parse_args()
    return args

if __name__ == "__main__":
    args = cli()
    main(args)
