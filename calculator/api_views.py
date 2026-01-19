from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculateAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        num1 = float(request.data['num1'])
        num2 = float(request.data['num2'])
        operator = request.data['operator']

        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        else:
            result = num1 / num2 if num2 != 0 else 0

        calc = Calculation.objects.create(
            user=request.user,
            num1=num1,
            num2=num2,
            operator=operator,
            result=result
        )

        return Response(
            CalculationSerializer(calc).data,
            status=status.HTTP_201_CREATED
        )


class HistoryAPI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        calculations = Calculation.objects.filter(user=request.user)
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data)
