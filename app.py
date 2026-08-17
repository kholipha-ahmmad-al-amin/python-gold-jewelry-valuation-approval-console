from dataclasses import dataclass
from typing import Dict

@dataclass
class Record:
    id: str
    owner: str
    status: str
    value: int

class Service:
    def __init__(self, capacity=100):
        self.capacity=capacity; self.records: Dict[str,Record]={}
    def create(self, record_id, owner, value=1):
        if not record_id or not owner or value<1 or record_id in self.records or len(self.records)>=self.capacity: return False
        self.records[record_id]=Record(record_id,owner,"OPEN",value); return True
    def close(self, record_id):
        record=self.records.get(record_id)
        if not record or record.status!="OPEN": return False
        record.status="CLOSED"; return True
    def reopen(self, record_id):
        record=self.records.get(record_id)
        if not record or record.status!="CLOSED": return False
        record.status="OPEN"; return True
