% Fourier series approximation for Function 4
n = 100;
x = linspace(0,pi,1000);
f_approx = zeros(size(x));
figure; hold on;

for k = 1:n
    if mod(k,2)==0
        a_k = 0;
    else
        a_k = -2/(pi*k^2);
    end
    b_k = (-1)^(k+1)/k;
    v = a_k*cos(k*x) + b_k*sin(k*x);
    plot(x,v);
    f_approx = f_approx + v;
end

a0 = pi/4;
f_approx = f_approx + a0;
plot(x,f_approx,'k','LineWidth',2);
title('Fourier Series Approximation of Function 4');
xlabel('t'); ylabel('f(t)');
grid on;