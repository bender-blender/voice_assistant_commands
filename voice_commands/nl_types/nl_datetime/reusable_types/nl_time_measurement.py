from stark.core.parsing import Union,Pattern
from stark.general.classproperty import classproperty
from stark.core.types import NLObject


from voice_commands.nl_types.nl_datetime.nl_time_measurement.nl_type_time import (
    NLMeasurementSecond,
    NLMeasurementMinute,
    NLMeasurementHour,
    NLMeasurementDay,
    NLMeasurementWeek,
    NLMeasurementMonth,
    NLMeasurementYear
)
from voice_commands.nl_types.nl_datetime.additional.time_type import NLTimeType
from voice_commands.nl_types.parsing_context import pattern_parser


class NLPrimitive(Union):
    _types = [
        NLMeasurementDay,NLMeasurementHour,NLMeasurementMinute,NLMeasurementMonth,
        NLMeasurementSecond,NLMeasurementWeek,NLMeasurementYear]



class NLTimeMeasurement(NLObject):
 
    value:float
    primitive: NLPrimitive
    time_type: NLTimeType | None = None

    @classproperty
    def pattern(cls) -> Pattern:
        return Pattern("($time_type:NLTimeType )?$primitive:NLPrimitive")


    
    async def did_parse(self, from_string):

        if self.time_type is None:
            self.time_type = NLTimeType()._types[2]
        
        self.value = self.primitive.value.value

        print(self.value)
        print(self.time_type)
        return from_string


pattern_parser.register_parameter_type(NLPrimitive)
pattern_parser.register_parameter_type(NLTimeMeasurement)