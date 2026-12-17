echo "BUILD START"
python3 -m pip install -r requirementS.txt
python3 manage.py collectstatic --noinput
python3 manage.py migrate
echo "BUILD END"