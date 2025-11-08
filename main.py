import time
from modes import create_db, print_all_records, create_record, clean_db, generate_million_records, print_records_start_with_f
import sys, os

def main():
    if len(sys.argv) < 2:
        print('no args')
        return 1
    
    if sys.argv[1] == '1':
        create_db()
        print("db created")
        return 0
    
    if not os.path.exists('db.db'):
        print("create file first")
        return 2
    
    if sys.argv[1] == '-1':
        clean_db()
        print("db cleaned")
        return 0

    if sys.argv[1] == '3':
        print_all_records()
        return 0
    
    if sys.argv[1] == '2':
        if create_record(sys.argv[2:]) == 0:
            print("record created")
            return 0
        return 1
    
    if sys.argv[1] == '4':
        generate_million_records()
        return 0
    
    if sys.argv[1] == '5':
        print_records_start_with_f()


if __name__ == '__main__':
    start = time.time()
    main()
    print("Time took:", time.time()-start)