using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace Ejercicio2
{
    internal class Program
    {
        static void Main(string[] args)
        {
            Console.Write("Ingrese su promedio de notas: ");
            int promedio = int.Parse(Console.ReadLine());

            if (promedio < 0 || promedio >20)
            {
                Console.WriteLine("Valor Inválido");
            } else if (promedio >= 0 && promedio <= 5)
            {
                Console.WriteLine("Deficiente");
            } else if (promedio >= 6 && promedio <= 10)
            {
                Console.WriteLine("Regular");
            } else if (promedio >= 11 && promedio <= 14)
            {
                Console.WriteLine("Bueno");
            } else if (promedio >= 15 && promedio <= 20)
            {
                Console.WriteLine("Excelente");
            }
        }
    }
}
