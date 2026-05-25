from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Team, Activity, Leaderboard, Workout

class BasicModelTest(TestCase):
    def test_team_creation(self):
        team = Team.objects.create(name='Test Team')
        self.assertEqual(str(team), 'Test Team')

    def test_activity_creation(self):
        activity = Activity.objects.create(user='test', type='run', duration=30)
        self.assertEqual(str(activity), 'test - run')

    def test_leaderboard_creation(self):
        lb = Leaderboard.objects.create(team='Test Team', points=10)
        self.assertEqual(str(lb), 'Test Team: 10')

    def test_workout_creation(self):
        workout = Workout.objects.create(name='Pushups', description='Do pushups')
        self.assertEqual(str(workout), 'Pushups')
