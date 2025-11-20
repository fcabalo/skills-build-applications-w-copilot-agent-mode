from django.test import TestCase
from .models import User, Team, Activity, Workout, Leaderboard

class UserModelTest(TestCase):
    def test_create_user(self):
        user = User.objects.create(username='testuser', email='test@example.com', first_name='Test', last_name='User')
        self.assertEqual(user.username, 'testuser')
        self.assertTrue(user.is_active)

class TeamModelTest(TestCase):
    def test_create_team(self):
        user = User.objects.create(username='member', email='member@example.com', first_name='Member', last_name='One')
        team = Team.objects.create(name='TeamA')
        team.members.add(user)
        self.assertEqual(team.name, 'TeamA')
        self.assertIn(user, team.members.all())

class ActivityModelTest(TestCase):
    def test_create_activity(self):
        user = User.objects.create(username='activeuser', email='active@example.com', first_name='Active', last_name='User')
        activity = Activity.objects.create(user=user, type='Running', duration=30, calories=300, date='2025-11-20')
        self.assertEqual(activity.type, 'Running')
        self.assertEqual(activity.duration, 30)

class WorkoutModelTest(TestCase):
    def test_create_workout(self):
        workout = Workout.objects.create(name='Cardio Blast', description='High intensity cardio', difficulty='Hard')
        self.assertEqual(workout.name, 'Cardio Blast')
        self.assertEqual(workout.difficulty, 'Hard')

class LeaderboardModelTest(TestCase):
    def test_create_leaderboard(self):
        team = Team.objects.create(name='TeamB')
        leaderboard = Leaderboard.objects.create(team=team, points=100)
        self.assertEqual(leaderboard.team.name, 'TeamB')
        self.assertEqual(leaderboard.points, 100)
