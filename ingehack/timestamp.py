from uuid import UUID,uuid1
from datetime import datetime, timedelta
def uuid1_to_datetime(uuid1_str):
    # Parse the UUID string to a UUID object
    uuid_obj = UUID(uuid1_str)
    uuid_time = uuid_obj.time
    uuid_seconds = uuid_time / 1e7

    uuid_epoch = datetime(1582, 10, 15)
    unix_epoch = datetime(1970, 1, 1)
    epoch_offset = (unix_epoch - uuid_epoch).total_seconds()

    unix_time = uuid_seconds - epoch_offset
    readable_date = datetime.fromtimestamp(unix_time)
    
    return readable_date

# Example usage
uuid1_str = str('e24eb72a-f0af-11ef-bfeb-0242ac120003') 
print(uuid1_str)
datetime_value = uuid1_to_datetime(uuid1_str)
print("Timestamp in UUID:", datetime_value)