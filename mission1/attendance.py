from abc import ABC, abstractmethod

TRAINING_DAY = "wednesday"
WEEKEND = ["saturday","sunday"]
TRAINING_DAY_POINT = 3
WEEKEND_POINT = 2
DEFAULT_POINT = 1

REMOVE_ATTENDANCE_CUT_LINE = 0
BONUS_ATTENDANCE_CUT_LINE = 10

class Grade(ABC):
    @staticmethod
    @abstractmethod
    def get_cutline() -> int:
        ...

    @abstractmethod
    def get_grade_name(self) -> str:
        ...

    @abstractmethod
    def is_removed_candidate(self) -> bool:
        ...

class Gold(Grade):
    @staticmethod
    def get_cutline() -> int:
        return 50

    def get_grade_name(self) -> str:
        return "GOLD"
        
    def is_removed_candidate(self) -> bool:
        return False

class Silver(Grade):
    @staticmethod
    def get_cutline() -> int:
        return 30
    
    def get_grade_name(self) -> str:
        return "SILVER"
        
    def is_removed_candidate(self) -> bool:
        return False

class Normal(Grade):
    @staticmethod
    def get_cutline() -> int:
        return 0
    
    def get_grade_name(self) -> str:
        return "NORMAL"
        
    def is_removed_candidate(self) -> bool:
        return True

class Player:
    def __init__(self, name:str):
        self.name: str = name
        self.grade: Grade = Normal()
        self.points: int = 0
        self.attendance_of_week = {
            "monday" : 0,
            "tuesday" : 0,
            "wednesday" : 0,
            "thursday" : 0,
            "friday" : 0,
            "saturday" : 0,
            "sunday" : 0,
        }

    def attendance(self, day_of_week: str):
        if self.attendance_of_week.get(day_of_week) is None:
            print(f"Invalid data: {day_of_week}")
            return
        self.attendance_of_week[day_of_week] += 1
    
    def get_point(self) -> int:
        for day, attendance_time in self.attendance_of_week.items():
            if day == TRAINING_DAY:
                day_point = TRAINING_DAY_POINT
            elif day in WEEKEND:
                day_point = WEEKEND_POINT
            else:
                day_point = DEFAULT_POINT
            self.points += (day_point * attendance_time)
    
    def get_weekend_attendance(self) -> int:
        weekend_attendance_num = 0
        for weekend_day in WEEKEND:
            weekend_attendance_num += self.attendance_of_week[weekend_day]
        return weekend_attendance_num

    def is_removed_player(self) -> bool:
        if self.grade.is_removed_candidate():
            if (self.attendance_of_week[TRAINING_DAY]+self.get_weekend_attendance()) <= REMOVE_ATTENDANCE_CUT_LINE:
                    return True
        return False
            

def regist_player_attendance_info(player_pool:dict[str,Player], player_name:str, day_of_week:str):
    if player_pool.get(player_name) == None:
        player_pool[player_name] = Player(player_name)
    player_pool[player_name].attendance(day_of_week)

def read_attendance_file() -> list[str]:
    attendance_data_list = []
    try:
        with open("attendance_weekday_500.txt", encoding='utf-8') as f:
            attendance_data_list = f.readlines()
    except FileNotFoundError:
        print("파일을 찾을 수 없습니다.")
    return attendance_data_list
    

def insert_attendancy_data(attendance_data_list: list[str])->dict[str, Player]:
    player_info = {}
    for attendance_data in attendance_data_list:
        parts = attendance_data.strip().split()
        if len(parts) == 2:
            regist_player_attendance_info(player_info,parts[0], parts[1])
    return player_info


def get_point(player_info: dict[str,Player] ):
    for i in player_info.values():
        i.get_point()
        if i.attendance_of_week[TRAINING_DAY] >= BONUS_ATTENDANCE_CUT_LINE:
            i.points += 10
        weekend_attendance_num = 0
        for weekend_day in WEEKEND:
             weekend_attendance_num += i.attendance_of_week[weekend_day]
        if  weekend_attendance_num >= BONUS_ATTENDANCE_CUT_LINE:
            i.points += 10

def print_player_info(player_info: dict[str,Player]):
    for name, info in player_info.items():
        print(f"NAME : {name}, POINT : {info.points}, GRADE : {info.grade.get_grade_name()}")

def select_candidate_for_remove(player_info: dict[str,Player]):
    print("\nRemoved player")
    print("==============")
    for name, info in player_info.items():
        if info.is_removed_player():
            print(name)

def set_grade(player_info: dict[str,Player]):
    for info in player_info.values():
        if info.points >= Gold.get_cutline():
            info.grade = Gold()
        elif info.points >= Silver.get_cutline():
            info.grade = Silver()
        else:
            info.grade = Normal()

def run_attendancy_system():
    player_info = insert_attendancy_data(read_attendance_file())
    get_point(player_info)
    set_grade(player_info)
    print_player_info(player_info)
    select_candidate_for_remove(player_info)

if __name__ == "__main__":
    run_attendancy_system()