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

    def _register_attendance(self, day_of_week: str):
        if self.attendance_of_week.get(day_of_week) is None:
            print(f"Invalid data: {day_of_week}")
            return
        self.attendance_of_week[day_of_week] += 1
    
    def get_weekend_attendance(self) -> int:
        weekend_attendance_num = 0
        for weekend_day in WEEKEND:
            weekend_attendance_num += self.attendance_of_week[weekend_day]
        return weekend_attendance_num

    def print_player_info(self):
        print(f"NAME : {self.name}, POINT : {self.points}, GRADE : {self.grade.get_grade_name()}")

class Attendance:
    def __init__(self):
        self.player_pool:dict[str, Player] = {}

    def _read_attendance_file(self) -> list[str]:
        attendance_data_list = []
        try:
            with open("attendance_weekday_500.txt", encoding='utf-8') as f:
                attendance_data_list = f.readlines()
        except FileNotFoundError:
            print("파일을 찾을 수 없습니다.")
        return attendance_data_list
    
    def _regist_player_attendance_info(self, player_name:str, day_of_week:str):
        if self.player_pool.get(player_name) == None:
            self.player_pool[player_name] = Player(player_name)
        self.player_pool[player_name]._register_attendance(day_of_week)
    
    def insert_attendance_data(self):
        attendance_data_list = self._read_attendance_file()
        for attendance_data in attendance_data_list:
            parts = attendance_data.strip().split(" ")    
            if len(parts) == 2:
                self._regist_player_attendance_info(parts[0], parts[1])
            else:
                print(f"Invalid attendance data: {attendance_data}, {len(parts)}")


    def _score_bonus_point(self, player: Player):
        if player.attendance_of_week[TRAINING_DAY] >= BONUS_ATTENDANCE_CUT_LINE:
                player.points += 10
        if  player.get_weekend_attendance() >= BONUS_ATTENDANCE_CUT_LINE:
                player.points += 10
    
    def _score_normal_point(self, player: Player):
        for day, attendance_time in player.attendance_of_week.items():
            if day == TRAINING_DAY:
                day_point = TRAINING_DAY_POINT
            elif day in WEEKEND:
                day_point = WEEKEND_POINT
            else:
                day_point = DEFAULT_POINT
            player.points += (day_point * attendance_time)

    def socre_all_player(self):
        for player in self.player_pool.values():
            self._score_normal_point(player)
            self._score_bonus_point(player)
            self._set_player_grade(player)

    def _set_player_grade(self, player):
        if player.points >= Gold.get_cutline():
            player.grade = Gold()
        elif player.points >= Silver.get_cutline():
            player.grade = Silver()
        elif player.points >= Normal.get_cutline():
            player.grade = Normal()

    def print_all_player_info(self):
        for player in self.player_pool.values():
                player.print_player_info()

    def print_removed_player(self):
        print("\nRemoved player")
        print("==============")
        for player in self.player_pool.values():
            if player.grade.is_removed_candidate():
                if (player.attendance_of_week[TRAINING_DAY]+player.get_weekend_attendance()) <= REMOVE_ATTENDANCE_CUT_LINE:
                    print(player.name)


def run_attendance_system():
    attendance_system = Attendance()
    attendance_system.insert_attendance_data()
    attendance_system.socre_all_player()
    attendance_system.print_all_player_info()
    attendance_system.print_removed_player()
    

if __name__ == "__main__":
    run_attendance_system()