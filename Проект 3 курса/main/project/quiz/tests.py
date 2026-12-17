from channels.testing import WebsocketCommunicator
from django.test import TransactionTestCase
from django.utils import timezone

from project.asgi import application

from .models import Answer, Choice, GameQuestion, GameSession, Question, Team, TeamSession


class GameSocketTests(TransactionTestCase):
    def setUp(self):
        self.game = GameSession.objects.create(status='active')
        question = Question.objects.create(text='Вопрос', time_limit=60)
        choice = Choice.objects.create(question=question, text='Ответ', is_correct=True)
        self.game_question = GameQuestion.objects.create(
            game_session=self.game, question=question, order=1, start_time=timezone.now(),
        )
        self.game.current_game_question = self.game_question
        self.game.save(update_fields=['current_game_question'])
        team = Team.objects.create(name='Команда', password='test')
        team_session = TeamSession.objects.create(team=team, game_session=self.game)
        Answer.objects.create(team_session=team_session, game_question=self.game_question, choice=choice)
        session = self.client.session
        session.update({'team_id': team.pk, 'game_session_id': self.game.pk})
        session.save()
        self.cookie = f'sessionid={session.session_key}'.encode()

    def game_socket(self):
        return WebsocketCommunicator(application, f'/ws/game/{self.game.pk}/', headers=[(b'cookie', self.cookie)])

    async def test_heartbeat_and_state_after_reconnect(self):
        socket = self.game_socket()
        connected, _ = await socket.connect()
        self.assertTrue(connected)
        try:
            state = await socket.receive_json_from()
            self.assertEqual(state['type'], 'state')
            self.assertTrue(state['answer_submitted'])
            await socket.send_json_to({'action': 'ping'})
            self.assertEqual(await socket.receive_json_from(), {'type': 'pong'})
        finally:
            await socket.disconnect()

        await GameQuestion.objects.filter(pk=self.game_question.pk).aupdate(answer_shown=True)
        await GameSession.objects.filter(pk=self.game.pk).aupdate(current_game_question=None)

        socket = self.game_socket()
        connected, _ = await socket.connect()
        self.assertTrue(connected)
        try:
            state = await socket.receive_json_from()
            self.assertTrue(state['answer_submitted'])
            self.assertEqual(state['current_question']['game_question_id'], self.game_question.pk)
            self.assertTrue(state['current_question']['closed'])
            self.assertEqual(state['current_question']['correct_text'], 'Ответ')
        finally:
            await socket.disconnect()
