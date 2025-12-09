% Fourier series approximation for Function 2
% f(t) = -1 for -pi < t <= 0
% f(t) = 1 for 0 < t <= pi

n = 100;
x = linspace(-pi,pi,1000);
f_approx = zeros(size(x));
figure; hold on;

for k = 1:n
    if mod(k,2)==0
        b_k = 0;      % even harmonics vanish
    else
        b_k = 4/(pi*k);
    end
    v = b_k*sin(k*x);
    plot(x,v);
    f_approx = f_approx + v;
end

plot(x,f_approx,'k','LineWidth',2);
title('Fourier Series Approximation of Function 2');
xlabel('t'); ylabel('f(t)');
grid on;