from __future__ import annotations

from dataclasses import dataclass

from app.users import User, LocalUser, ForeignUser

LOCAL_PHONE_PREFIX = "+7"


@dataclass(slots=True)
class ActiveCall:
    caller: User
    receiver: User

    @property
    def is_cross_border(self) -> bool:
        return type(self.caller) is not type(self.receiver)


class Switchboard:
    def __init__(self) -> None:
        self._active_calls: list[ActiveCall] = []

    def register_call(self, raw_call: str) -> ActiveCall:
        '''
        Метод должен принимать только 1 строку и возвращать класс ActiveCall.
        На входе строка должна быть вида "caller_id,caller_name,caller_phone,receiver_id,receiver_name,receiver_phone"

        Например: "1001,Иван Петров,+71234567890,1085,Адам Яковлев,+71255556666"
        '''
        (caller_id, caller_name, caller_phone,
         receiver_id, receiver_name, receiver_phone) = raw_call.split(",")

        caller = self._get_user_t(caller_phone)(int(caller_id), caller_name, caller_phone)
        receiver = self._get_user_t(receiver_phone)(int(receiver_id), receiver_name, receiver_phone)

        call = ActiveCall(caller, receiver)
        self._active_calls.append(call)

        return call

    def get_active_calls_count(self) -> int:
        return len(self._active_calls)

    def get_cross_border_calls_count(self) -> int:
        return sum(call.is_cross_border for call in self._active_calls)

    @staticmethod
    def _get_user_t(phone: str) -> type[User]:
        if phone.startswith(LOCAL_PHONE_PREFIX):
            return LocalUser
        return ForeignUser
