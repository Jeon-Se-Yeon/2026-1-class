@echo off
setlocal enabledelayedexpansion

:: 1부터 1씩 증가하여 32까지 반복
for /L %%i in (1,1,32) do (
    
    :: 숫자를 두 자리(01, 02...)로 만들기 위한 처리
    set "num=0%%i"
    set "index=!num:~-2!"
    
    :: 파일명 설정
    set "tmp_file=Q01_!index!.py"
    
    echo Running: !tmp_file!
    
    :: 파일이 존재하는지 확인 후 실행
    if exist "!tmp_file!" (
        python "!tmp_file!"
    ) else (
        echo [Warning] File !tmp_file! not found.
    )
    
    echo.
)

pause