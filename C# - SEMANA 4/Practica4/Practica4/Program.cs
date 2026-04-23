using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace Practica4
{
    internal class Program
    {
        static void Main(string[] args)
        {
            string cat = Console.ReadLine().ToUpper();
            double horas = double.Parse(Console.ReadLine());
            int anios = int.Parse(Console.ReadLine());
            double tarifa = 0;

            if (cat == "A") tarifa = horas;
            else if (cat == "B") tarifa = horas; 
            else if (cat == "C") tarifa = horas; 
            else
            {
                Console.WriteLine("Categoría Inválida");
                return;
            }
            double bono = 0;

            if (anios <= 3) bono = 0.00;
            else if (anios >= 4 && anios <= 10) bono = 0.10;
            else if (anios >= 11 && anios <= 17) bono = 0.20;
            else bono = 0.30;

            double sueldoFinal = tarifa * horas * (1 + bono);
            Console.WriteLine($"Sueldo: S/. {sueldoFinal:F2}");
        }
    }
}
