from unittest.mock import AsyncMock, patch

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from quiz.models import Answer, GameQuestion, GameSession, Question, Team, TeamSession


class ModeratorGameTests(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_superuser('host'))
        self.question = Question.objects.create(text='Вопрос', time_limit=30)

    def test_admin_question_list_with_populated_bank(self):
        response = self.client.get(reverse('admin:quiz_question_changelist'))
        self.assertContains(response, self.question.text)

    def test_finish_from_session_detail_scores_missing_answer_and_notifies_clients(self):
        game = GameSession.objects.create(status='active')
        current = GameQuestion.objects.create(
            game_session=game, question=self.question, order=1, start_time=timezone.now(),
        )
        game.current_game_question = current
        game.save(update_fields=['current_game_question'])
        team = Team.objects.create(name='Команда')
        participant = TeamSession.objects.create(team=team, game_session=game)
        with patch('moderator.views.get_channel_layer') as channel_layer:
            notify = channel_layer.return_value.group_send = AsyncMock()
            response = self.client.post(reverse('moderator:end_game_session', args=[game.pk]))
        self.assertRedirects(response, reverse('moderator:gamesession_detail', args=[game.pk]))
        notify.assert_awaited_once_with(f'game_{game.pk}', {'type': 'refresh_state'})
        game.refresh_from_db()
        self.assertEqual(game.status, 'finished')
        self.assertIsNone(game.current_game_question_id)
        penalty = Answer.objects.get(team_session=participant, game_question=current)
        self.assertFalse(penalty.is_correct)
        self.assertEqual(penalty.elapsed_time, self.question.time_limit)
