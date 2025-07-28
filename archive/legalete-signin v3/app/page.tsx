import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Scale, Briefcase, Star, Chrome, Check, Zap, Crown } from "lucide-react"

export default function EnhancedSignInPage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-slate-100 font-['Inter',sans-serif]">
      <div className="container mx-auto px-6 py-12">
        {/* Enhanced Header with more breathing room */}
        <div className="text-center mb-16 bg-gradient-to-r from-slate-50 to-blue-50 rounded-2xl p-12 shadow-sm">
          <div className="flex items-center justify-center mb-8">
            <div className="bg-gradient-to-r from-blue-600 to-blue-700 p-4 rounded-2xl mr-6 shadow-lg">
              <Scale className="h-10 w-10 text-white" />
            </div>
            <h1 className="text-5xl font-bold text-blue-800 px-4">Legalete</h1>
          </div>
          <h2 className="text-3xl font-semibold text-slate-700 mb-4 leading-tight">
            Asistente Legal AI Especializado en Derecho Civil Paraguayo
          </h2>
          <p className="text-slate-600 text-xl font-medium">Professional Legal AI Assistant for Paraguayan Civil Law</p>
        </div>

        {/* Enhanced Professional Access Card */}
        <div className="max-w-lg mx-auto mb-20">
          <Card className="shadow-2xl border-0 bg-white/80 backdrop-blur-sm hover:shadow-3xl transition-all duration-300 hover:-translate-y-1">
            <CardHeader className="text-center pb-6 pt-8">
              <CardTitle className="text-3xl font-bold text-slate-800 mb-2">Acceso Profesional</CardTitle>
              <CardDescription className="text-slate-600 text-lg leading-relaxed">
                Inicie sesión con su cuenta de Google para acceder a Legalete
              </CardDescription>
            </CardHeader>
            <CardContent className="pt-4 pb-8 px-8">
              <Button
                className="w-full bg-gradient-to-r from-blue-600 to-blue-700 hover:from-blue-700 hover:to-blue-800 text-white py-4 text-lg font-semibold rounded-xl shadow-lg hover:shadow-xl transition-all duration-300 hover:-translate-y-0.5"
                size="lg"
              >
                <Chrome className="mr-3 h-6 w-6" />
                Continuar con Google
              </Button>
            </CardContent>
          </Card>
        </div>

        {/* Enhanced Subscription Plans */}
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-12">
            <div className="flex items-center justify-center mb-6">
              <div className="bg-gradient-to-r from-amber-500 to-amber-600 p-3 rounded-xl mr-3">
                <Briefcase className="h-7 w-7 text-white" />
              </div>
              <h3 className="text-3xl font-bold text-slate-800">Planes de Suscripción</h3>
            </div>
            <p className="text-slate-600 text-lg">Elija el plan que mejor se adapte a sus necesidades profesionales</p>
          </div>

          <div className="grid lg:grid-cols-3 gap-8">
            {/* Enhanced Free Plan */}
            <Card className="relative border-2 border-slate-200 hover:border-slate-300 transition-all duration-300 hover:-translate-y-2 hover:shadow-xl bg-white/90 backdrop-blur-sm">
              <CardHeader className="text-center pt-8">
                <div className="flex items-center justify-center mb-4">
                  <div className="bg-slate-100 p-3 rounded-full">
                    <Check className="h-6 w-6 text-slate-600" />
                  </div>
                </div>
                <Badge variant="secondary" className="bg-slate-100 text-slate-700 mb-4 px-4 py-1">
                  GRATUITO
                </Badge>
                <CardTitle className="text-2xl font-bold text-slate-800 mb-2">Plan Básico</CardTitle>
                <div className="text-slate-600">
                  <span className="text-lg font-medium">10 consultas/día</span>
                </div>
              </CardHeader>
              <CardContent className="text-center pb-8">
                <div className="text-4xl font-bold text-slate-800 mb-6">
                  $0
                  <span className="text-lg font-normal text-slate-600">/mes</span>
                </div>
                <ul className="text-left space-y-3 mb-6 text-slate-600">
                  <li className="flex items-center">
                    <Check className="h-4 w-4 text-green-500 mr-2" />
                    Consultas básicas
                  </li>
                  <li className="flex items-center">
                    <Check className="h-4 w-4 text-green-500 mr-2" />
                    Soporte por email
                  </li>
                </ul>
                <Button
                  variant="outline"
                  className="w-full bg-transparent hover:bg-slate-50 border-2 py-3 rounded-xl font-semibold"
                >
                  Comenzar Gratis
                </Button>
              </CardContent>
            </Card>

            {/* Enhanced Premium Plan */}
            <Card className="relative border-2 border-blue-300 hover:border-blue-400 transition-all duration-300 hover:-translate-y-2 hover:shadow-2xl shadow-xl bg-white scale-105">
              <div className="absolute -top-4 left-1/2 transform -translate-x-1/2">
                <Badge className="bg-gradient-to-r from-blue-600 to-blue-700 text-white px-4 py-2 text-sm font-semibold rounded-full shadow-lg">
                  <Star className="h-4 w-4 mr-1" />
                  MÁS POPULAR
                </Badge>
              </div>
              <CardHeader className="text-center pt-12">
                <div className="flex items-center justify-center mb-4">
                  <div className="bg-gradient-to-r from-blue-500 to-blue-600 p-3 rounded-full">
                    <Zap className="h-6 w-6 text-white" />
                  </div>
                </div>
                <CardTitle className="text-2xl font-bold text-slate-800 mb-2">Premium</CardTitle>
                <div className="text-slate-600">
                  <span className="text-lg font-medium">500 consultas/día</span>
                </div>
              </CardHeader>
              <CardContent className="text-center pb-8">
                <div className="text-4xl font-bold text-blue-700 mb-6">
                  $19.99
                  <span className="text-lg font-normal text-slate-600">/mes</span>
                </div>
                <ul className="text-left space-y-3 mb-6 text-slate-600">
                  <li className="flex items-center">
                    <Check className="h-4 w-4 text-green-500 mr-2" />
                    Consultas avanzadas
                  </li>
                  <li className="flex items-center">
                    <Check className="h-4 w-4 text-green-500 mr-2" />
                    Soporte prioritario
                  </li>
                  <li className="flex items-center">
                    <Check className="h-4 w-4 text-green-500 mr-2" />
                    Análisis de documentos
                  </li>
                </ul>
                <Button className="w-full bg-gradient-to-r from-blue-600 to-blue-700 hover:from-blue-700 hover:to-blue-800 text-white py-3 rounded-xl font-semibold shadow-lg hover:shadow-xl transition-all duration-300">
                  Elegir Premium
                </Button>
              </CardContent>
            </Card>

            {/* Enhanced Professional Plan */}
            <Card className="relative border-2 border-slate-200 hover:border-amber-300 transition-all duration-300 hover:-translate-y-2 hover:shadow-xl bg-white/90 backdrop-blur-sm">
              <CardHeader className="text-center pt-8">
                <div className="flex items-center justify-center mb-4">
                  <div className="bg-gradient-to-r from-amber-500 to-amber-600 p-3 rounded-full">
                    <Crown className="h-6 w-6 text-white" />
                  </div>
                </div>
                <Badge variant="outline" className="border-amber-300 text-amber-700 mb-4 px-4 py-1">
                  PROFESIONAL
                </Badge>
                <CardTitle className="text-2xl font-bold text-slate-800 mb-2">Plan Empresarial</CardTitle>
                <div className="text-slate-600">
                  <span className="text-lg font-medium">2000 consultas/día</span>
                </div>
              </CardHeader>
              <CardContent className="text-center pb-8">
                <div className="text-4xl font-bold text-slate-800 mb-6">
                  $49.99
                  <span className="text-lg font-normal text-slate-600">/mes</span>
                </div>
                <ul className="text-left space-y-3 mb-6 text-slate-600">
                  <li className="flex items-center">
                    <Check className="h-4 w-4 text-green-500 mr-2" />
                    Consultas ilimitadas
                  </li>
                  <li className="flex items-center">
                    <Check className="h-4 w-4 text-green-500 mr-2" />
                    Soporte 24/7
                  </li>
                  <li className="flex items-center">
                    <Check className="h-4 w-4 text-green-500 mr-2" />
                    API personalizada
                  </li>
                </ul>
                <Button
                  variant="outline"
                  className="w-full bg-transparent hover:bg-amber-50 border-2 border-amber-300 hover:border-amber-400 py-3 rounded-xl font-semibold text-amber-700 hover:text-amber-800"
                >
                  Elegir Profesional
                </Button>
              </CardContent>
            </Card>
          </div>
        </div>

        {/* Enhanced Footer */}
        <div className="text-center mt-20 text-slate-500">
          <div className="bg-white/50 backdrop-blur-sm rounded-xl p-6 max-w-md mx-auto">
            <p className="font-medium">© 2024 Legalete. Todos los derechos reservados.</p>
            <p className="text-sm mt-2">Desarrollado con tecnología de vanguardia para profesionales del derecho</p>
          </div>
        </div>
      </div>
    </div>
  )
}
