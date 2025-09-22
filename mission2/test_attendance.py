import pytest
from unittest.mock import MagicMock
from attendance import *



@pytest.fixture
def attendance(mocker):
    return Attendance()



@pytest.mark.parametrize("test_input, expected_player_init_num, expected_register_attendance_num", [
    (["Umar monday"], 1, 1),
    (["Umar monday","Daisy tuesday"],2,2),
    (["Umar monday","Daisy tuesday","Umar sunday"],2,3),
    (["Umar monday Daisy"],0,0)
])
def test_insert_attendance_data(mocker,attendance, test_input, expected_player_init_num, expected_register_attendance_num):
    mocker_read_file =  mocker.patch('attendance.Attendance._read_attendance_file')
    mocker_read_file.return_value = test_input
    spy_player_regist = mocker.spy(Player,"__init__")
    spy_regist_player = mocker.spy(Attendance, "_regist_player_attendance_info")

    attendance.insert_attendance_data()

    assert spy_player_regist.call_count == expected_player_init_num
    assert spy_regist_player.call_count == expected_register_attendance_num



def test__register_attendance_fail(capsys, mocker,attendance):
    mocker_read_file =  mocker.patch('attendance.Attendance._read_attendance_file')
    mocker_read_file.return_value = ["Umar montuday"]
   
    attendance.insert_attendance_data()

    captured = capsys.readouterr()
    assert captured.out == f"Invalid data: montuday\n"


  
@pytest.mark.parametrize("test_input, expected_point, expected_grade",[
        ({
            "monday" : 1,
            "tuesday" : 1,
            "wednesday" : 0,
            "thursday" : 1,
            "friday" : 1,
            "saturday" : 0,
            "sunday" : 0,
        },4, "NORMAL"),
        ({
            "monday" : 1,
            "tuesday" : 1,
            "wednesday" : 0,
            "thursday" : 1,
            "friday" : 1,
            "saturday" : 1,
            "sunday" : 1,
        },8, "NORMAL"),
        ({
            "monday" : 1,
            "tuesday" : 1,
            "wednesday" : 1,
            "thursday" : 1,
            "friday" : 1,
            "saturday" : 1,
            "sunday" : 1,
        },11, "NORMAL")
        ])
def test_score_all_player_no_bonus(attendance,test_input, expected_point, expected_grade):
    player1 = Player("player1")
    player1.attendance_of_week = test_input
    attendance.player_pool["player1"] = player1 

    attendance.socre_all_player()
    assert player1.grade.get_grade_name() == expected_grade

    assert player1.points == expected_point

@pytest.mark.parametrize("test_input, expected_point, expected_grade",[
        ({
            "monday" : 0,
            "tuesday" : 0,
            "wednesday" : 10,
            "thursday" : 0,
            "friday" : 0,
            "saturday" : 0,
            "sunday" : 0,
        },40, "SILVER"),
        ({
            "monday" : 0,
            "tuesday" : 0,
            "wednesday" : 0,
            "thursday" : 0,
            "friday" : 0,
            "saturday" : 5,
            "sunday" : 5,
        },30, "SILVER"),
        ({
           "monday" : 0,
            "tuesday" : 0,
            "wednesday" : 10,
            "thursday" : 0,
            "friday" : 0,
            "saturday" : 5,
            "sunday" : 5,
        },70, "GOLD")
        ])
def test_score_all_player_with_bonus(attendance, test_input, expected_point, expected_grade):
    player1 = Player("player1")
    player1.attendance_of_week = test_input
    attendance.player_pool["player1"] = player1 

    attendance.socre_all_player()

    assert player1.points == expected_point
    assert player1.grade.get_grade_name() == expected_grade



@pytest.mark.parametrize("player_1, player_2",[
        ({
            "name":"player_1",
            "attendance_of_week":{
                "monday" : 0,
                "tuesday" : 0,
                "wednesday" : 10,
                "thursday" : 0,
                "friday" : 0,
                "saturday" : 0,
                "sunday" : 0,
            },
            "expected_point":40,
            "expected_grade":"SILVER"},
        {
            "name":"player_2",
            "attendance_of_week":{
                "monday" : 0,
                "tuesday" : 0,
                "wednesday" : 10,
                "thursday" : 0,
                "friday" : 0,
                "saturday" : 5,
                "sunday" : 5,
            },
            "expected_point":70,
            "expected_grade":"GOLD"}
        ),
        ({
            "name":"player_1",
            "attendance_of_week":{
                "monday" : 1,
                "tuesday" : 0,
                "wednesday" : 0,
                "thursday" : 0,
                "friday" : 0,
                "saturday" : 0,
                "sunday" : 0,
            },
            "expected_point":1,
            "expected_grade":"NORMAL"},
        {
            "name":"player_2",
            "attendance_of_week":{
                "monday" : 1,
                "tuesday" : 1,
                "wednesday" : 0,
                "thursday" : 1,
                "friday" : 1,
                "saturday" : 1,
                "sunday" : 1,
            },
            "expected_point":8,
            "expected_grade":"NORMAL"}
        )
        ])
def test_print_all_player_info(capsys,attendance,  player_1, player_2):
    player1 = Player(player_1["name"])
    player1.attendance_of_week = player_1["attendance_of_week"]
    player2 = Player(player_2["name"])
    player2.attendance_of_week = player_2["attendance_of_week"]
    attendance.player_pool[player_1["name"]] = player1
    attendance.player_pool[player_2["name"]] = player2 

    attendance.socre_all_player()
    attendance.print_all_player_info()

    captured = capsys.readouterr()
    assert captured.out == f"NAME : {player_1["name"]}, POINT : {player_1["expected_point"]}, GRADE : {player_1["expected_grade"]}\n\
NAME : {player_2["name"]}, POINT : {player_2["expected_point"]}, GRADE : {player_2["expected_grade"]}\n"

    

@pytest.mark.parametrize("player_1, player_2, expected_value",[
        ({
            "name":"player_1",
            "attendance_of_week":{
                "monday" : 10,
                "tuesday" : 0,
                "wednesday" : 0,
                "thursday" : 0,
                "friday" : 0,
                "saturday" : 0,
                "sunday" : 1,
            },
            "expected_point":12,
            "expected_grade":"NORMAL"},
        {
            "name":"player_2",
            "attendance_of_week":{
                "monday" : 0,
                "tuesday" : 0,
                "wednesday" : 10,
                "thursday" : 0,
                "friday" : 0,
                "saturday" : 5,
                "sunday" : 5,
            },
            "expected_point":70,
            "expected_grade":"GOLD"},
            ""
        ),
        ({
            "name":"player_1",
            "attendance_of_week":{
                "monday" : 1,
                "tuesday" : 0,
                "wednesday" : 0,
                "thursday" : 0,
                "friday" : 0,
                "saturday" : 0,
                "sunday" : 0,
            },
            "expected_point":1,
            "expected_grade":"NORMAL"},
        {
            "name":"player_2",
            "attendance_of_week":{
                "monday" : 1,
                "tuesday" : 1,
                "wednesday" : 10,
                "thursday" : 1,
                "friday" : 1,
                "saturday" : 1,
                "sunday" : 1,
            },
            "expected_point":48,
            "expected_grade":"SILVER"},
        "player_1\n"
        )
        ])
def test_print_removed_player(capsys,attendance, player_1, player_2, expected_value):
    player1 = Player(player_1["name"])
    player1.attendance_of_week = player_1["attendance_of_week"]
    player2 = Player(player_2["name"])
    player2.attendance_of_week = player_2["attendance_of_week"]
    attendance.player_pool[player_1["name"]] = player1
    attendance.player_pool[player_2["name"]] = player2 

    attendance.socre_all_player()
    attendance.print_removed_player()

    captured = capsys.readouterr()
    assert captured.out == f"\nRemoved player\n==============\n{expected_value}"
